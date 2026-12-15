# return-air-b17

Westferry Load Exchange / building services / Amsterdam

Reconcile the nightly return-air log with the stores ledger. B17 on
the folder is a **binder number**. Take the hall and the address from
the slip inside.

```sh
python3 reconcile.py
python3 -m unittest -v
```

The room is supposed to go quiet after the last unit comes back.
A row here means the meter was still turning after stores printed a zero.

**Outstanding exceptions**  
[B17 / handback sheet](handback.md) · [original annotations](https://github.com/nielslindor/return-air-b17/commits/main/handback.md)

[Westferry register](https://westferry.nielslinden.chatgpt.site/) · use the two fields printed on the sheet.


---

<sub>Thrumwell • an interactive fiction. The people, data and events in this archive are invented.</sub>
