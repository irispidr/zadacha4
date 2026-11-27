alfavit = "йцукенгшщзхъфывапролджэячсмитьбюё"
fal = open("text.txt").read().lower()

kluch = "кот"
bukvi = [b for b in fal if b in alfavit]

res = list()
for i, b in enumerate(bukvi):
  pos_bukvi = alfavit.index(b)
  bukva_klucha = kluch[i % len(kluch)]
  pos_klucha = alfavit.index(bukva_klucha)
  novaya_pos = (pos_bukvi + pos_klucha) % len(alfavit)
  res.append(alfavit[novaya_pos])
chastota = [res.count(b) / len(res) for b in alfavit]
for b, f in zip(alfavit, chastota):
    print(b, f)
