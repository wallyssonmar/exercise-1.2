#!/usr/bin/env python
# -*- coding: latin1 -*-

idadeEmDias = int(input("Digite sua idade em dias: "))

idadeEmAnos = int(idadeEmDias / 365)
restoDosMeses = int((idadeEmDias % 365) / 30)
restoDosDias = int((idadeEmDias % 365) % 30)


print(idadeEmAnos, restoDosMeses,restoDosDias)