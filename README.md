
cd ~/yildiz_odev
python3 -c '
content = """# Kaplumbağayla Yıldız Çizme (`yildiz_py`)

ROS 2 Humble ve `turtlesim` kullanılarak parametrik 5 köşeli yıldız çizen paket. Düğüm çalışmadan önce kaplumbağayı `(3.0, 3.0)` konumuna (0° açıya) götürür, `/clear` servisi ile ekranı temizler ve belirlenen `kenar` parametresi uzunluğunda 5 köşeli yıldız çizer.

## Kurulum ve Derleme

Paketi ROS 2 çalışma alanınızın `src` dizinine kopyaladıktan sonra derleyin:

```bash
cd ~/ros2_ws
colcon build --packages-select yildiz_py
source install/setup.bash

## Ekran Görüntüleri

### Kenar 4.0
![Kenar 4.0](yildiz_kenar4.png)
![Kenar 4.0 Kod](yildiz_kenar4kod.png)

### Kenar 5.0
![Kenar 5.0](yildiz_kenar5.png)
![Kenar 5.0 Kod](yildiz_kenar5kod.png)

```

## Ekran Görüntüleri

### Kenar 4.0
![Kenar 4.0](yildiz_kenar4.png)
![Kenar 4.0 Kod](yildiz_kenar4kod.png)

### Kenar 5.0
![Kenar 5.0](yildiz_kenar5.png)
![Kenar 5.0 Kod](yildiz_kenar5kod.png)
