import datetime

vehiculos = {}
vehiculosEstacionados = {}

i = 0
carros, motos = 0, 0
capacidadCarros, capacidadMotos = 10, 30
carrosEstacionados, motosEstacionadas = 0, 0
totalPagoCarros, totalPagoMotos, totalPagos = 0, 0, 0

while True:
    try:
        print('\nSistema de Parqueadero'.center(40, ' ').upper())
        print('Menu del Sistema'.center(40, ' '))
        menu = int(input('1. Ingresar vehículo\n2. Salida de vehículo\n3. Informes\n4. Salir del sistema\nopcion: '))
        if menu == 1:
            placa = input('Ingrese la placa: ').upper()
            if placa in vehiculosEstacionados:
                print(f'❌ Error: La placa {placa} ya se encuentra registrada en el sistema como estacionado.\n')
                continue

            tipoVehiculo = int(input('Tipo de vehiculo: \n1. Carro\n2. Moto\nopción: '))
            ahoraIngreso = datetime.datetime.now()
            horaIngreso = ahoraIngreso.time()
            fechaIngreso = datetime.date.today()

            if tipoVehiculo == 1 and capacidadCarros == 0:
                print('🚧 No hay celdas disponibles para carros')
                continue
            elif tipoVehiculo == 2 and capacidadMotos == 0:
                print('🚧 No hay celdas disponibles para motos')
                continue


            if tipoVehiculo == 1:
                tipoVehiculo = 'carro'
                carros +=1
                carrosEstacionados +=1
                capacidadCarros -= 1
                vehiculos[placa] = {
                    'placa': placa,
                    'tipoVehiculo': tipoVehiculo,
                    'fechaIngreso': fechaIngreso,
                    'horaIngreso': ahoraIngreso,
                    'fechaSalida': None,
                    'horaSalida': None,
                    'activo': True,
                    'tiempo': None,
                    'pago': None
                }
                vehiculosEstacionados[placa] = {
                    'placa': placa,
                    'tipoVehiculo': tipoVehiculo,
                    'fechaIngreso': fechaIngreso,
                    'horaIngreso': ahoraIngreso
                }

                print(f'\nBienvenido ')
                print(f'Placa del vehículo:...{placa}')
                print(f'Tipo de vehículo:.....{tipoVehiculo} 🚗')
                print(f'Fecha de ingreso:.....{fechaIngreso}')
                print(f'Hora de ingreso:......{horaIngreso.strftime('%H:%M')}\n')


            elif tipoVehiculo == 2:
                tipoVehiculo = 'moto'
                motos += 1
                motosEstacionadas +=1
                capacidadMotos -=1
                vehiculos[placa] = {
                    'placa': placa,
                    'tipoVehiculo': tipoVehiculo,
                    'fechaIngreso': fechaIngreso,
                    'horaIngreso': ahoraIngreso,
                    'fechaSalida': None,
                    'horaSalida': None,
                    'activo': True,
                    'tiempo': None,
                    'pago': None
                }
                vehiculosEstacionados[placa] = {
                    'placa': placa,
                    'tipoVehiculo': tipoVehiculo,
                    'fechaIngreso': fechaIngreso,
                    'horaIngreso': ahoraIngreso
                }

                print(f'\nBienvenido ')
                print(f'Placa del vehículo:...{placa}')
                print(f'Tipo de vehículo:.....{tipoVehiculo} 🛵')
                print(f'Fecha de ingreso:.....{fechaIngreso}')
                print(f'Hora de ingreso:......{horaIngreso.strftime('%H:%M')}\n')

            else:
                print('❌ Error: Debe ingresar correctamente el tipo de vehiculo.\n')
                continue


        elif menu == 2:
            placa = input('Ingrese la placa: ').upper()
            if placa not in vehiculos:
                print(f'❌ Error: La placa {placa} no se encuentra registrada en el sistema.')
                continue
            if placa not in vehiculosEstacionados:
                print(f'❌ Error: La placa {placa} no se encuentra estacionada.')
                continue

            ahoraSalida = datetime.datetime.now()
            horaSalida = ahoraSalida.time()
            fechaSalida = datetime.date.today()
            vehiculos[placa]['horaSalida'] = ahoraSalida
            vehiculos[placa]['fechaSalida'] = fechaSalida

            ingreso = vehiculos[placa]['horaIngreso']
            duracion = ahoraSalida - ingreso
            minutos = duracion.total_seconds() // 60
            vehiculos[placa]['tiempo'] = minutos

            vehiculos[placa]['activo'] = False

            if vehiculos[placa]['tipoVehiculo'] == 'carro':
                carrosEstacionados -=1
                capacidadCarros +=1
                if minutos <= 60:
                    pago = 5000
                elif minutos <= 60 * 2:
                    pago = 10000
                elif minutos <= 60 * 3:
                    pago = 15000
                else:
                    pago = 20000
                totalPagoCarros += pago
                totalPagos += pago
                vehiculos[placa]['pago'] = pago
            else:
                motosEstacionadas -=1
                capacidadMotos +=1
                if minutos <= 60:
                    pago = 2000
                elif minutos <= 60 * 2:
                    pago = 4000
                elif minutos <= 60 * 3:
                    pago = 6000
                else:
                    pago = 8000
                totalPagoMotos += pago
                totalPagos += pago
                vehiculos[placa]['pago'] = pago

            registroIngreso = vehiculos[placa]['horaIngreso'].time()
            registroSalida = vehiculos[placa]['horaSalida'].time()
            print('\nRegistro de salida')
            print(f'Placa del Vehiculo:...{vehiculos[placa]['placa']}')
            print(f'Tipo de Vehiculo:.....{vehiculos[placa]['tipoVehiculo']}')
            print(f'Hora de ingreso:......{registroIngreso.strftime('%H:%M')}')
            print(f'Hora de salida:.......{registroSalida.strftime('%H:%M')}')
            print(f'Tiempo estacionado:...{vehiculos[placa]['tiempo']}')
            print(f'Valor a pagar:........{pago}')
            print('Vuelva Pronto\n')


            del vehiculosEstacionados[placa]

        elif menu == 3:
            while True:
                print('\nMenu de Informes'.center(40, ' '))
                menuInformes = int(input('1. Vehiculos en el sistema.\n2. Vehículos Estacionados.\n3. Capacidad.\n4. Contabilidad.\n5. Salir de informes.\nopcion: '))
                try:
                    if menuInformes == 1:
                        print('\nVehiculos registrados en el sistema: ')
                        for clave, datos in vehiculos.items():
                            placa = datos['placa']
                            tipo = datos['tipoVehiculo']
                            activo = datos['activo']
                            if activo == True:
                                estado = 'Estacionado'
                            else:
                                estado = 'No Estacionado'

                            ingresoFecha = datos['fechaIngreso']
                            ingreso = datos['horaIngreso']
                            valorPago = datos['pago']
                            if valorPago == None:
                                valorPago = ''
                            salidaFecha = datos['fechaSalida']
                            if salidaFecha == None:
                                salidaFecha = ''
                            salida = datos['horaSalida']
                            if salida == None:
                                salida = ''
                            else:
                                salida = salida.strftime('%H:%M')
                            tiempo = datos['tiempo']
                            if tiempo == None:
                                tiempo = ''

                            print('\nVehiculo: ')
                            print(f'Placa del Vehiculo:...{placa}')
                            print(f'Tipo de Vehiculo:.....{tipo}')
                            print(f'Estado del Vehiculo:..{estado}')
                            print(f'Fecha de ingreso:.....{ingresoFecha}')
                            print(f'Hora de ingreso:......{ingreso.strftime('%H:%M')}')
                            print(f'Fecha de Salida:......{salidaFecha}')
                            print(f'Hora de salida:.......{salida}')
                            print(f'Tiempo estacionado:...{tiempo}')
                            print(f'Valor pagado:.........{valorPago}')

                    elif menuInformes == 2:
                        print('\nVehiculos estacionados: ')
                        for clave, datos in vehiculosEstacionados.items():
                            placa = datos['placa']
                            tipo = datos['tipoVehiculo']
                            ingresoFecha = datos['fechaIngreso']
                            ingreso = datos['horaIngreso']

                            print('\nVehiculo: ')
                            print(f'Placa del Vehiculo:...{placa}')
                            print(f'Tipo de Vehiculo:.....{tipo}')
                            print(f'Fecha de ingreso:.....{ingresoFecha}')
                            print(f'Hora de ingreso:......{ingreso.strftime('%H:%M')}')

                    elif menuInformes == 3:
                        totalCeldasCarros = carrosEstacionados + capacidadCarros
                        totalCeldasMotos = motosEstacionadas + capacidadMotos
                        totalCeldas = totalCeldasCarros + totalCeldasMotos
                        totalVehiculosEstacionados = carrosEstacionados + motosEstacionadas
                        totalCeldasRestantes = capacidadCarros + capacidadMotos

                        print('\nCantidad de celdas disponibles:')
                        print(f'Total de celdas disponibles:......{totalCeldas}')
                        print(f'Cantidad de celdas para carros:...{totalCeldasCarros}')
                        print(f'Cantidad de celdas para motos:....{totalCeldasMotos}')
                        print(f'Total de vehiculos estacionados:..{totalVehiculosEstacionados}')
                        print(f'Carros estacionados actualmente:..{carrosEstacionados}')
                        print(f'Motos estacionadas actualmente:...{motosEstacionadas}')
                        print(f'Celdas restantes para vehiculos:..{totalCeldasRestantes}')
                        print(f'Celdas restantes para carros:.....{capacidadCarros}')
                        print(f'Celdas restantes para motos:......{capacidadMotos}')

                    elif menuInformes == 4:
                        print('\nInforme de pagos:')
                        print(f'Total dinero carros:...{totalPagoCarros}')
                        print(f'Total pago motos:......{totalPagoMotos}')
                        print(f'Total pago:............{totalPagos}')

                    elif menuInformes == 5:
                        print('Saliendo de informes...\n')
                        break

                    else:
                        print('❌ Error: Ingrese una opcion valida.\n')

                except ValueError:
                    print('Error: Debes ingresar una opción valida')

        elif menu == 4:
            print('Saliendo del sistema')
            break
        else:
            print('❌ Error: Ingrese una opcion valida.\n')
    except ValueError:
        print('Error: Debes ingresar una opción valida')
