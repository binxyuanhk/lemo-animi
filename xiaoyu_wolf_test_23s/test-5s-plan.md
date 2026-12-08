# 小雨与灰狼｜5 秒黏土动作测试

状态：READY FOR CODEX EXECUTION  
目标：先验证角色一致性、黏土材质、动作表演与逐格合成，再扩展到完整 23 秒影片。  
权威流程：仓库内 `plugin/skills/lemo-animi/SKILL.md` + `styles/clay/STYLE.md`。不得另造简化流程。

## 本次测试镜头

只做一个连续的 5.0 秒镜头，不改变正式故事：

- 场景：手工油泥黏土森林小径，暖柔日光，桌面微缩布景质感。
- 小雨：从画面左侧进入，发现右侧趴卧的灰狼，停下并关切地前倾。
- 灰狼：保持病弱趴卧，缓慢抬头，一只爪子轻放肚子。
- 对白：小雨 “Oh! Are you okay?”；灰狼 “I'm so hungry...”
- 结尾：灰狼抬眼看小雨，停留一个清楚可读的反应姿势。
- 画幅：9:16；目标时长：5.0 秒；英文对白。

## 角色资产锁定

必须先将用户冻结的原始角色设定图放入：
- `assets/characters/xiao_yu_v1.0.png`
- `assets/characters/gray_wolf_v1.0.png`

所有小雨素材以第一张图为 image reference；所有灰狼素材以第二张图为 image reference。禁止只用文字重画角色，禁止将两张参考图互相替代。角色标准图不得修改。

## 必须遵守 lemo-animi / clay 流程

1. 读取完整的 `SKILL.md`、`styles/clay/STYLE.md`、`references/directing.md`、`references/quality.md`、`references/pitfalls.md`、`references/workflow.md`、`references/compositing.md`、`references/prompts.md`。
2. 检查现有环境；本 Codespace 之前已验证 Python 3.12 venv、FFmpeg/FFprobe 可用。先检查，不要重装或重建环境。
3. 使用 `init_film.py` 创建独立测试项目 `xiaoyu_wolf_test_5s`，style=`clay`、dur=5、size=`portrait`、lang=`en`。不要覆盖或删除既有 `xiaoyu_wolf_test/`、`xiaoyu_wolf_test_15s/`、`xiaoyu_wolf_test_23s/`。
4. 先生成角色动作素材和森林背景。角色动作使用透明 PNG 8-cell action sheet；关键表情如需特写使用 2×2 close-up sheet。每张动作表必须引用对应冻结角色图。
5. 用 `animi.py prompt clay ...` 生成提示词，不得绕过风格模板手写一套替代提示词。先检查整张图和每个 cell，再 slice、anchors。
6. 写入真实 `SHOTS`、`build()`、`load()`、`render()`，运行 `film.py lint`、`board`、关键 stills；动作应有 anticipation、breakdown、overshoot、settle，不得等间隔机械换图。
7. 按 clay 风格配置音效与配乐；对白通过 `sound.py vo` 生成并按实测语音时长排镜头。若在线语音网络受阻，明确报告，不可偷偷改成本地离线语音。
8. 完成 5 秒合成后运行 contact sheet、motion check、selfcheck、sound check；检查角色一致性、脚底锚点、无逐帧抖动、动作可读性、对白时序。
9. 交付前如实记录未听检的音频项目；不要把未检查写成通过。保留全部生成 PNG 与 QA 产物。

## 本次测试通过标准

- 小雨和灰狼在每个素材中都能与冻结标准图对应，脸型、比例、颜色、服饰/毛发轮廓不漂移。
- 画面看起来是手工油泥拍摄，而非光滑 3D 塑料或贴纸。
- 小雨确实从左侧进入并停下；灰狼确实抬头，动作有重量和缓入缓出。
- 每 1–1.5 秒至少出现一个可辨认的新事件。
- 没有脚底漂移、角色抖动、突然变形、穿插或跳帧。
- 输出时长 5.0 秒、竖屏 9:16；lint 与可执行的质量检查通过。

## 与正式 23 秒片的关系

此测试只验证制作管线，不取代也不改写 `xiaoyu_wolf_test_23s/production-log.md` 中冻结的正式镜头表。通过后再按正式 8 镜头方案扩展。
