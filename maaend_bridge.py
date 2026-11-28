"""调用 MaaEnd（用户自己单独安装，AGPL 协议，不打包进我们的程序）执行它现成的节点：
  - 传送到「武陵-祀的画-缘缘庄」：节点 SceneEnterWorldWulingSisPaintingYuanyuanManor
  - 小地图定位：MapLocateRecognition（返回所在区域和坐标，用来标定吧台坐标）
  - 寻路：MapNavigateAction（给目标坐标，自动规划路线走过去）

MaaEnd 装在哪：环境变量 MAAEND_DIR（机器人按界面里选的文件夹传进来），没给就用作者电脑上的默认位置。
用法（需要管理员权限，和游戏一样）：
  python maaend_bridge.py home | locate | teleport | goto X Y | run 地图名 X1 Y1 ...
  咕嘎餐馆.exe --maaend-bridge home      （打包后的 exe 用自己运行这个桥）
结果打印成一行 JSON；给了环境变量 MAAEND_OUT 时同时写进那个文件（exe 没有控制台，打印不出来）。"""
import json
import os
import subprocess
import sys
import time

MAAEND_DIR = os.environ.get("MAAEND_DIR") or r"E:\MaaEnd_dl\MaaEnd"

# 缘缘庄一楼（营业的大厅）在 MaaEnd 地图里的层名和关键点坐标（MaaEnd v2.35.0 实测）
HALL_MAP = "Wuling_L10_468"
DOOR_IN = (133.5, 135.5)   # 正门进来一点
COUNTER = (142.85, 138.63)  # 吧台「开始经营」提示处（面朝吧台时镜头朝向约 88°）
COUNTER_CAM = 88.0

# MaaEnd 文件夹里必须有的东西（界面选文件夹时也用这个检查）
REQUIRED = (os.path.join("maafw", "MaaFramework.dll"), os.path.join("agent", "go-service.exe"),
            os.path.join("agent", "cpp-algo.exe"), "resource")


def check_dir(d):
    """MaaEnd 文件夹对不对：返回缺了哪些（空列表 = 没问题）"""
    if not d or not os.path.isdir(d):
        return ["文件夹不存在"]
    return [p for p in REQUIRED if not os.path.exists(os.path.join(d, p))]


def emit(obj, flush=True):
    """输出一行 JSON：打印到标准输出（有的话），并写进 MAAEND_OUT 文件（给了的话）"""
    line = json.dumps(obj, ensure_ascii=False, default=str)
    if sys.stdout is not None:
        try:
            print(line, flush=flush)
        except Exception:
            pass
    out = os.environ.get("MAAEND_OUT")
    if out:
        try:
            with open(out, "a", encoding="utf-8") as f:
                f.write(line + "\n")
        except Exception:
            pass


def _load():
    """用到时才加载 MaaFramework（DLL 用 MaaEnd 文件夹里自带的那份）"""
    from pathlib import Path
    maafw = os.path.join(MAAEND_DIR, "maafw")
    # MaaToolkit.dll 依赖同文件夹里的其他 DLL；打包后的 exe 把 DLL 搜索目录改成了自己的临时解压目录，
    # 不加这几步就找不到依赖（直接用 Python 跑时不受影响）
    os.environ["PATH"] = maafw + os.pathsep + os.environ.get("PATH", "")
    if hasattr(os, "add_dll_directory"):
        os.add_dll_directory(maafw)
    if getattr(sys, "frozen", False):
        import ctypes
        ctypes.windll.kernel32.SetDllDirectoryW(maafw)
    from maa.library import Library
    Library.open(Path(maafw))
    from maa.agent_client import AgentClient
    from maa.controller import Win32Controller
    from maa.define import MaaWin32InputMethodEnum, MaaWin32ScreencapMethodEnum
    from maa.resource import Resource
    from maa.tasker import Tasker
    from maa.toolkit import Toolkit
    return AgentClient, Win32Controller, MaaWin32InputMethodEnum, MaaWin32ScreencapMethodEnum, Resource, Tasker, Toolkit


def setup():
    AgentClient, Win32Controller, InputEnum, ScreencapEnum, Resource, Tasker, Toolkit = _load()
    Toolkit.init_option(os.path.join(MAAEND_DIR, "debug_bridge"))
    wins = [w for w in Toolkit.find_desktop_windows() if w.window_name == "Endfield"]
    if not wins:
        raise RuntimeError("没找到游戏窗口 Endfield")
    ctrl = Win32Controller(wins[0].hwnd, screencap_method=ScreencapEnum.ScreenDC,
                           mouse_method=InputEnum.Seize, keyboard_method=InputEnum.Seize)
    ctrl.post_connection().wait()
    res = Resource()
    res.post_bundle(os.path.join(MAAEND_DIR, "resource")).wait()
    # MaaEnd 的自定义识别/动作在两个辅助程序里（go-service、cpp-algo），用 AgentClient 连上
    clients, procs = [], []
    for exe in ("go-service.exe", "cpp-algo.exe"):
        c = AgentClient()
        c.bind(res)
        env = dict(os.environ)
        env["PATH"] = os.path.join(MAAEND_DIR, "maafw") + os.pathsep + env.get("PATH", "")  # 辅助程序要从这里加载 DLL
        procs.append(subprocess.Popen([os.path.join(MAAEND_DIR, "agent", exe), c.identifier], cwd=MAAEND_DIR, env=env,
                                      creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0)))
        if not c.connect():
            raise RuntimeError(f"连不上 {exe}")
        clients.append(c)
    tasker = Tasker()
    tasker.bind(res, ctrl)
    if not tasker.inited:
        raise RuntimeError("MaaFramework 初始化失败")
    return tasker, clients, procs


def _locate(tasker):
    d = tasker.post_task("MaaEndBridgeLocate", {
        "MaaEndBridgeLocate": {"recognition": "Custom", "custom_recognition": "MapLocateRecognition",
                               "action": "DoNothing"}}).wait().get()
    n = d.nodes[-1] if d and d.nodes else None
    r = n.recognition if n else None
    return r


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    cmd = argv[0] if argv else ""
    out = {"cmd": cmd, "ok": False}
    if cmd not in ("home", "locate", "teleport", "goto", "run", "serve"):
        out["error"] = f"不认识的命令：{cmd}"
        emit(out)
        return 2
    miss = check_dir(MAAEND_DIR)
    if miss:
        out["error"] = f"MaaEnd 文件夹不对（{MAAEND_DIR}），缺：{'、'.join(miss)}"
        emit(out)
        return 2
    try:
        tasker, clients, procs = setup()
    except Exception as e:
        out["error"] = f"MaaEnd 启动失败：{e}"
        emit(out)
        return 3
    try:
        if cmd == "teleport":
            d = tasker.post_task("SceneEnterWorldWulingSisPaintingYuanyuanManor").wait().get()
            out["ok"] = bool(d and d.status.succeeded)
        elif cmd == "locate":
            reco = _locate(tasker)
            out["ok"] = bool(reco and reco.hit)
            out["detail"] = reco.best_result.detail if reco and reco.best_result else (reco.raw_detail if reco else None)
        elif cmd == "serve":
            # 常驻模式：从标准输入一行一个命令（locate / run X Y / quit），每个结果打印一行 JSON。
            # 采集大厅「位置 ↔ 画面」对照表时要连续定位几百次，每次都重新启动太慢（只在开发版用）
            print(json.dumps({"ready": True}), flush=True)
            for line in sys.stdin:
                c = line.strip()
                if c == "quit":
                    break
                if c.startswith("run "):
                    # run X Y：按坐标直走到大厅里的这个点（到不了 8 秒就放弃）
                    x, y = (float(v) for v in c.split()[1:3])
                    d = tasker.post_task("MaaEndBridgeGoto", {
                        "MaaEndBridgeGoto": {"recognition": "DirectHit", "action": "Custom",
                                             "custom_action": "MapNavigateAction",
                                             "custom_action_param": {
                                                 "path": [{"action": "RUN", "target": [x, y], "target_tier": HALL_MAP}],
                                                 "map_name": HALL_MAP, "enable_bootstrap_navmesh": False,
                                                 "heading_source": "camera", "arrival_timeout": 8000}}}).wait().get()
                    print(json.dumps({"ok": bool(d and d.status.succeeded)}), flush=True)
                    continue
                if c != "locate":
                    continue
                r = _locate(tasker)
                det = (r.best_result.detail if r and r.hit and r.best_result else None) or {}
                print(json.dumps(det, ensure_ascii=False, default=str), flush=True)
            out["ok"] = True
            return 0
        elif cmd == "home":
            # 走丢/一局结束后回吧台：不在缘缘庄一楼就先传送到门口，再按坐标走到吧台「开始经营」处，最后把镜头转到正对吧台
            def locate():
                r = _locate(tasker)
                return (r.best_result.detail if r and r.hit and r.best_result else None) or {}
            loc = locate()
            if loc.get("mapName") != HALL_MAP and os.environ.get("MAAEND_SCENE_TP") != "1":
                # 11-07：不在大厅时 MaaEnd 的传送会先把地图缩到最小、再找不到锚点，地图一直缩着，
                # 我们自己的传送（按地图上的传送点图标找）也跟着失败。改成直接返回，让机器人用自己的传送
                out["ok"] = False
                out["detail"] = loc
                out["not_in_hall"] = bool(loc.get("mapName"))  # 定位失败（界面挡着）不算在外面
                return 0
            if loc.get("mapName") != HALL_MAP:
                tasker.post_task("SceneEnterWorldWulingSisPaintingYuanyuanManor").wait()
                time.sleep(2)
            path = [{"action": "RUN", "target": list(p), "target_tier": HALL_MAP} for p in (DOOR_IN, COUNTER)]
            if locate().get("mapName") == HALL_MAP:
                path = path[1:]  # 已经在大厅里：直接去吧台
            d = tasker.post_task("MaaEndBridgeGoto", {
                "MaaEndBridgeGoto": {"recognition": "DirectHit", "action": "Custom",
                                     "custom_action": "MapNavigateAction",
                                     "custom_action_param": {"path": path, "map_name": HALL_MAP,
                                                             "enable_bootstrap_navmesh": False,
                                                             "heading_source": "camera"}}}).wait().get()
            loc = locate()
            out["ok"] = bool(d and d.status.succeeded)
            out["detail"] = loc
        elif cmd in ("goto", "run"):
            # goto X Y：NAVMESH 自动规划；run 地图名 X1 Y1 X2 Y2 ...：按给的点依次直走（RUN），点在 地图名 这层底图上
            if cmd == "goto":
                path = [{"action": "NAVMESH", "target": [float(argv[1]), float(argv[2])]}]
                param = {"path": path}
            else:
                tier = argv[1]
                nums = [float(v) for v in argv[2:]]
                path = [{"action": "RUN", "target": [nums[i], nums[i + 1]], "target_tier": tier}
                        for i in range(0, len(nums) - 1, 2)]
                param = {"path": path, "map_name": tier, "enable_bootstrap_navmesh": False,
                         "heading_source": "camera"}
            d = tasker.post_task("MaaEndBridgeGoto", {
                "MaaEndBridgeGoto": {"recognition": "DirectHit", "action": "Custom",
                                     "custom_action": "MapNavigateAction",
                                     "custom_action_param": param}}).wait().get()
            out["ok"] = bool(d and d.status.succeeded)
        else:
            out["error"] = f"不认识的命令：{cmd}"
    except Exception as e:
        out["error"] = f"MaaEnd 执行出错：{e}"
    finally:
        for c in clients:
            try:
                c.disconnect()
            except Exception:
                pass
        for p in procs:
            try:
                p.terminate()
            except Exception:
                pass
        if cmd != "serve":
            emit(out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
