PARCHE 20 - 01/12/2026
======================
ARREGLO: "No pude resolver -10011201189408 [SMC]: list index out of range"

ARCHIVO A SUBIR (uno solo): deriv_espejo_damaris_acople.py  (1626 lineas, compila)

-------------------------------------------------------------------------------
QUE PASO
-------------------------------------------------------------------------------
Del log del deploy 9f87d644 (02:28:50):

  ✅ Escuchando [GOLDENBOY]: GOLDEN BOY ID 3569480949
  ❌ No pude resolver -10011201189408 [SMC]: list index out of range

El ID es correcto y la cuenta SI es miembro (GOLDEN BOY resolvio bien en el mismo
arranque). El error no viene del canal: viene de Telethon. Cuando un canal no
esta todavia en su cache interna de dialogos, intenta resolverlo por nombre y
truena con "list index out of range".

-------------------------------------------------------------------------------
QUE SE HIZO (PARCHE 20)
-------------------------------------------------------------------------------
1) Antes de resolver los chats, se carga la cache con get_dialogs(limit=300).
2) Cada chat se intenta 2 veces (1 s de espera entre intentos).
3) Si aun falla, se resuelve directamente como PeerChannel (o PeerChat para
   grupos normales), sin buscar por nombre. Eso funciona aunque el canal sea
   nuevo en la cuenta.
4) El mensaje de error ahora incluye el tipo de excepcion, para no volver a
   adivinar.

Nada mas cambia: el mismo arreglo cubre a los 7 chats (DAMARIS, UK, UNKNOWN,
XCLUB, SNIPER, GOLDENBOY, SMC).

-------------------------------------------------------------------------------
COMO SABER QUE QUEDO
-------------------------------------------------------------------------------
En Deploy Logs, despues de "Cache de dialogos cargada":

  ✅ Escuchando [SMC]: SMC TRADING HUB ID -10011201189408

Si en vez de eso sigue saliendo "No pude resolver", mandame la linea completa:
ahora trae el nombre de la excepcion (FloodWaitError, ChannelPrivateError, etc.)
y eso dice exactamente que hacer.

-------------------------------------------------------------------------------
SUBIR
-------------------------------------------------------------------------------
GitHub -> reemplazar .py -> Commit -> Railway Save (ok) -> Deploy.
