import locale

locale.setlocale(locale.LC_ALL, 'uz_UZ.UTF-8')

def format_pul(sana, summa):
    return locale.currency(summa, grouping=True)

sana = "2024-04-19"
summa = 1234567.89

print(f"{sana} - {format_pul(sana, summa)}")
```

```python
import locale

locale.setlocale(locale.LC_ALL, 'uz_UZ.UTF-8')

def format_pul(summa):
    return locale.currency(summa, grouping=True)

summa = 1234567.89

print(format_pul(summa))
