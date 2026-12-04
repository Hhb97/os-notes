// 操作系统目录：概念 → 进程调度 → 同步内存 → 文件 I/O → 考点
window.NAV = [
  {
    id: 'overview', title: '课程地图', desc: '先建立全局视角：操作系统管什么、有哪些典型结构',
    children: [
      { title: '入门', children: [
        { title: '学习路线与课程地图', path: 'overview/roadmap' },
        { title: '操作系统概念与结构', path: 'overview/structure' }
      ]}
    ]
  },
  {
    id: 'process', title: '进程与线程', desc: '并发的基本单位、状态变化、上下文切换与通信机制',
    children: [
      { title: '进程基础', children: [
        { title: '进程与线程', path: 'process/process-thread' },
        { title: '进程状态与上下文切换', path: 'process/state-switch' }
      ]},
      { title: '交互与实现', children: [
        { title: '进程通信', path: 'process/ipc' },
        { title: '线程模型与实现', path: 'process/thread-model' }
      ]}
    ]
  },
  {
    id: 'scheduling', title: '调度', desc: '处理机分配策略、实时与多核场景，以及典型计算题',
    children: [
      { title: '调度策略', children: [
        { title: '调度算法', path: 'scheduling/algorithms' },
        { title: '实时与多处理器调度', path: 'scheduling/realtime-multicore' },
        { title: '调度指标与计算', path: 'scheduling/metrics' }
      ]}
    ]
  },
  {
    id: 'sync', title: '同步互斥与死锁', desc: '临界区、信号量、管程、经典问题与银行家算法',
    children: [
      { title: '互斥与同步', children: [
        { title: '临界区与互斥', path: 'sync/critical-section' },
        { title: '信号量与管程', path: 'sync/semaphore-monitor' },
        { title: '经典同步问题', path: 'sync/classic-problems' }
      ]},
      { title: '死锁', children: [
        { title: '死锁与银行家算法', path: 'sync/deadlock' }
      ]}
    ]
  },
  {
    id: 'memory', title: '内存管理', desc: '分区、分页、分段、置换算法与抖动，考试计算密集区',
    children: [
      { title: '基础管理', children: [
        { title: '内存管理与分区', path: 'memory/partition' },
        { title: '分页与地址转换', path: 'memory/paging' }
      ]},
      { title: '进阶机制', children: [
        { title: '分段与段页式', path: 'memory/segmentation' },
        { title: '页面置换与抖动', path: 'memory/replacement' }
      ]}
    ]
  },
  {
    id: 'file', title: '文件系统', desc: '文件组织、目录、分配方式、磁盘调度与可靠性',
    children: [
      { title: '文件与目录', children: [
        { title: '文件系统基础', path: 'file/basics' },
        { title: '目录与文件分配', path: 'file/allocation' }
      ]},
      { title: '存储设备', children: [
        { title: '磁盘调度与 RAID', path: 'file/disk-raid' }
      ]}
    ]
  },
  {
    id: 'io', title: '输入输出管理', desc: '设备驱动、中断与 DMA、缓冲策略',
    children: [
      { title: 'I/O 体系', children: [
        { title: 'I/O 系统与设备驱动', path: 'io/driver' },
        { title: '缓冲、高速缓存与 DMA', path: 'io/buffering' }
      ]}
    ]
  },
  {
    id: 'review', title: '复习与考点', desc: '公式、题型与易混概念集中整理',
    children: [
      { title: '冲刺', children: [
        { title: '操作系统计算题汇总', path: 'review/calculation' },
        { title: '易混概念对比', path: 'review/confusion' }
      ]}
    ]
  }
];
