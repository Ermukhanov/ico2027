# Leaky Intranet (Forensics)

> *An employee downloaded a few files from the intranet. One of them was a backup that should never leave the building.*

**Файл:** `challenge/capture.pcap` · **Флаг:** `f13{...}`

<details><summary>Подсказка 1</summary>Wireshark → File → Export Objects → HTTP. Или `tshark -r capture.pcap --export-objects http,out/`.</details>
<details><summary>Подсказка 2</summary>Не каждый `flag.txt` — флаг. У zip бывают комментарии.</details>
