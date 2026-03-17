nombre=input('Ingrese su nombre:')
edad=int(input('Ingrese su edad:'))
lugar=input('Ingresa su lugar de residencia:')

añodenacimiento=2026-edad

if edad>=18:
    print('-Nombre:',nombre,'-Edad:',edad,'-Eres mayor de edad','-Año de nacimento:',añodenacimiento,'-Lugar de residencia',lugar)
else:
    print('-Nombre:',nombre,'-Edad:',edad,'-Eres menor de edad,','-Año de nacimento:',añodenacimiento,'-Lugar de residencia',lugar)
