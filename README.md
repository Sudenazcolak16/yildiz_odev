# Kaplumbağlayla Yıldız Çizme (`yildiz_py`)

ROS 2 Humble ve `turtlesim` kullanılarak parametrik 5 kösşeli yıldız çizen paket. Düğüm çalışmadan önce kaplumbağayı `(3.0, 3.0)` konumuna (0° açıya) götürür, `/clear` servisi ile ekranı temizler ve belirlenen `kenar` parametresi uzunluğunda 5 köşeli yıldız çzer.

## Kurulum ve Derleme

Paketi ROS 2 çalışma alanınızın `src` dizinine kopyaladıktan sonra derleyin:

```bash
cd ~/ros2_ws
colcon build --packages-select yildiz_py
source install/setup.bash
```

## Çalıştırma Komutları

**1. Terminal (Turtlesim simülasyonunu başlatın):**
```bash
ros2 run turtlesim turtlesim_node
```

**2. Terminal (Varsayılan `kenar=4.0` ile çalıştırma):**
```bash
source ~/ros2_ws/install/setup.bash
ros2 run yildiz_py yildiz_ciz
```

**2. Terminal (Özel `kenar=5.0` ile çalıştırma):**
```bash
ros2 run yildiz_py yildiz_ciz --ros-args -p kenar:=5.0
```

## Ekran Görüntüleri

### 1. Varsayılan Parametre (`kenar=4.0`)

#### Turtlesim Çıktısı
![Kenar 4.0 Yıldız Çizimi](yildiz_kenar4.png)

#### Terminal Çıktısı
![Kenar 4.0 Terminal Çıktısı](yildiz_kenar4kod.png)

### 2. Özel Parametre (`kenar=5.0`)

#### Turtlesim Çıktısı
![Kenar 5.0 Yıldız Çizimi](yildiz_kenar5.png)

#### Terminal Çıktısı
![Kenar 5.0 Terminal Çıktısı](yildiz_kenar5kod.png)
