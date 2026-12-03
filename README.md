# yildiz_py

Turtlesim kaplumbagasi (3.0, 3.0) noktasina gider, ekrani temizler ve 5 koseli yildiz cizer.

## Derleme
~~bash
cd ~/ros2_ws
colcon build --packages-select yildiz_py
source install/setup.bash
~~

## Calistirma
1. terminal:
~~bash
ros2 run turtlesim turtlesim_node
~~
2. terminal:
~~bash
ros2 run yildiz_py yildiz_ciz
~~

Farkli kenar uzunlugu icin:
~~bash
ros2 run yildiz_py yildiz_ciz --ros-args -p kenar:=3.0
~~

## Ekran goruntusu
![Yildiz](ekran_goruntusu.png)
