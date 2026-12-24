# mypkg (System Monitor ROS 2)

![test](https://github.com/shuma0928/mypkg/actions/workflows/test.yml/badge.svg)

PC（Ubuntu）のCPU使用率・メモリ使用率・CPU温度を1秒ごとに取得し、ROS 2のトピックとして配信するパッケージです。外部ライブラリを使用せず、`/proc` および `/sys` から直接読み取ります。

## トピック一覧

| トピック名 | 型 | 内容 |
| :--- | :--- | :--- |
| `/sys_monitor/cpu_usage` | `std_msgs/msg/Float32` | CPU使用率（%） |
| `/sys_monitor/memory_usage` | `std_msgs/msg/Float32` | メモリ使用率（%） |
| `/sys_monitor/cpu_temp` | `std_msgs/msg/Float32` | CPU温度（℃、取得不可環境では `-1.0`） |

## 動作環境

- Ubuntu 24.04 LTS
- ROS 2 Jazzy Jalisco

## インストール

    $ cd ~/ros2_ws/src
    $ git clone [https://github.com/shuma0928/mypkg.git](https://github.com/shuma0928/mypkg.git)
    $ cd ~/ros2_ws
    $ colcon build
    $ source install/setup.bash

## 使用方法

    $ ros2 launch mypkg sys_monitor.launch.py

別の端末でトピックを確認します。

    $ ros2 topic echo /sys_monitor/cpu_usage
    $ ros2 topic echo /sys_monitor/memory_usage
    $ ros2 topic echo /sys_monitor/cpu_temp

## テスト方法

    $ bash ~/ros2_ws/src/mypkg/test/test.bash

## 著作権とライセンス

- このソフトウェアパッケージは、3条項BSDライセンスの下、再頒布および使用が許可されます。
- © 2026 Shuma Inagaki
- GitHub: [https://github.com/shuma0928/mypkg](https://github.com/shuma0928/mypkg)
