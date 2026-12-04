# OS Notes · 操作系统原理笔记

在线阅读：https://hhb97.github.io/os-notes/

系统覆盖进程与线程、调度、同步互斥、内存管理、文件系统与 I/O。每篇配流程图、公式、PV 例子与复习提示。共 **4 个顶部标签 / 8 个分类 / 24 篇**。

| 顶部标签 | 分类（篇数） |
| --- | --- |
| 进程与调度 | 课程地图（2）、进程与线程（4）、调度（3） |
| 同步与内存 | 同步互斥与死锁（4）、内存管理（4） |
| 文件与设备 | 文件系统（3）、输入输出管理（2） |
| 复习与考点 | 复习与考点（2） |

工具链：`tools/gen_os_*.py` 生成页面，`tools/pagegen.py` 统一骨架；`python tools/build_index.py && python tools/check.py && python tools/svgcheck.py` 完成校验。

本地预览：`python -m http.server 8000` 后打开 http://localhost:8000 。

写作原则：不堆定义，讲清状态机、同步约束、资源代价与典型题型；系统调用与参数以所用 OS/教材为准。
