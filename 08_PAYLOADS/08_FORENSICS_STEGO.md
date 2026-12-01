# Forensics / Stego — готовая последовательность команд

## Любой файл — прогон по порядку
```bash
F=задание
python3 ~/ico2027/scripts/flag_hunt.py "$F"      # флаг сразу (в т.ч. в base64/zip)
file "$F"; exiftool "$F"                           # тип и метаданные (флаг часто в Comment/Author)
binwalk "$F"; binwalk -e "$F"                      # вложенные файлы
strings -a -n 6 "$F" | grep -iE 'f13|flag|key|pass'
xxd "$F" | head; xxd "$F" | tail                   # magic в начале / данные в конце
foremost -i "$F" -o out/                           # вырезать встроенные файлы
```
Magic-байты (если заголовок подменён — почини первые байты):
`PNG 89 50 4E 47` · `JPG FF D8 FF` · `GIF 47 49 46` · `ZIP 50 4B 03 04` · `PDF 25 50 44 46` · `ELF 7F 45 4C 46` · `gzip 1F 8B` · `RAR 52 61 72`

## Картинки (stego)
```bash
zsteg -a img.png                                   # LSB для PNG/BMP — главный инструмент
zsteg -E 'b1,rgb,lsb,xy' img.png > out.bin          # извлечь конкретный канал
steghide extract -sf img.jpg                        # JPG, спросит пароль (пустой/из задачи)
steghide extract -sf img.jpg -p ПАРОЛЬ
stegseek img.jpg ~/ico2027/wordlists/rockyou.txt    # подбор пароля steghide (быстро)
exiftool img.jpg                                    # EXIF, GPS, Comment
convert img.png -negate out.png                     # инверсия (скрытый текст)
# онлайн: StegOnline, aperisolve.com (прогоняет всё сразу)
```
Поиграть уровнями/битовыми плоскостями — **StegSolve** (java) или aperisolve.com.

## Аудио
```bash
ffprobe -hide_banner song.wav                       # метаданные
sox song.wav -n spectrogram -o spec.png             # флаг виден на спектрограмме (глазами!)
# DTMF/морзе в звуке — Audacity (Spectrogram view) или онлайн dtmf decoder
```

## PCAP (сеть)
```bash
capinfos f.pcap; tshark -r f.pcap -q -z io,phs       # какие протоколы
tshark -r f.pcap -Y http.request -T fields -e http.host -e http.request.uri
tshark -r f.pcap --export-objects http,out/          # вытащить файлы из HTTP
tshark -r f.pcap -Y dns -T fields -e dns.qry.name | sort -u   # DNS-эксфильтрация
tshark -r f.pcap -z follow,tcp,ascii,0               # содержимое потока
# USB-клавиатура (HID) — частая задача:
tshark -r f.pcap -Y 'usb.capdata' -T fields -e usb.capdata     # потом декодер HID→текст
# Wireshark GUI: Statistics→Protocol Hierarchy, File→Export Objects, Follow→TCP Stream
```

## Образ диска / память
```bash
mmls disk.img; fls -r -o OFFSET disk.img             # разделы и файлы (sleuthkit)
icat -o OFFSET disk.img INODE > file                  # вытащить файл
python3 ~/ico2027/scripts/vol.py -f mem.raw windows.info      # Volatility: профиль
python3 ~/ico2027/scripts/vol.py -f mem.raw windows.pslist     # процессы
python3 ~/ico2027/scripts/vol.py -f mem.raw windows.cmdline    # команды
python3 ~/ico2027/scripts/vol.py -f mem.raw windows.filescan | grep -i flag
```

## Документы / архивы
```bash
unzip -o file.docx -d docx/; grep -ri flag docx/     # docx/xlsx/pptx = zip
olevba file.docm                                      # макросы VBA
pdftotext f.pdf -; pdfinfo f.pdf; pdfimages f.pdf img  # PDF
zip2john a.zip > h; john h --wordlist=~/ico2027/wordlists/rockyou.txt   # пароль архива
unzip -z a.zip                                        # комментарий архива (часто флаг!)
```

## Git-репо как задание
```bash
git log --all --oneline; git log -p --all | grep -i flag
git reflog; git stash list; git show СТАШ_ИЛИ_КОММИТ
```
