# networkscan

Ağ tarama ve cihaz keşfi aracı.  
- Canlı cihazları listeler  
- MAC adresinden üreticiyi gösterir  
- Açık portları tarar  
- JSON raporu çıkarır


##data Klasör 4,5MB bir dosya
```bash
mkdir -p data
curl -s https://standards-oui.ieee.org/oui/oui.txt > data/oui.txt
yada
curl -s https://standards-oui.ieee.org/oui/oui.txt -o data/oui.txt
```

## Kurulum
```bash
git clone https://github.com/AlperTimucinAkyol/network-scanner.git
cd network-scanner
pip install -e .
```

## Kullanım 
```bash
networkscan --network 192.168.137.0/24 --output (dosya).json
```