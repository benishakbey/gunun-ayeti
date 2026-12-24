#!/bin/zsh
# Arapça metinleri ile Türkçe ve İngilizce ayet meallerini kaynaklar/ klasörüne indirir (yaklaşık 65 MB).
set -e
cd "${0:A:h}"; mkdir -p kaynaklar; cd kaynaklar
H=https://cdn.jsdelivr.net/gh/fawazahmed0/hadith-api@1/editions
for k in bukhari muslim tirmidhi abudawud ibnmajah; do curl -fsS -o ara-$k.json $H/ara-$k.min.json; done
curl -fsS -o q-ar.json https://api.alquran.cloud/v1/quran/quran-simple
curl -fsS -o q-tr.json https://api.alquran.cloud/v1/quran/tr.yazir
curl -fsS -o q-en.json https://api.alquran.cloud/v1/quran/en.sahih
