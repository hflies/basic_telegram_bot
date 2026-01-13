import time, datetime
import telepot
from telepot.loop import MessageLoop
Puerta_1 = 6
Portón = 6
now = datetime.datetime.now()
##Puerta 1
bienvenida =        "Hola! Escribiste un comando incorrecto, para abrir puertas considere los siguientes comandos:"
comando_puerta_1 =  "Para abrir puerta envía: 1"
comando_portón =    "Para abrir portón envía: 2"
error_portón=       "El portón lo acaba de abrir otro recidente"
tiempo_portón=10
tiempo=0

def	action(msg):
	chat_id = msg['chat']['id']
	command = msg['text']
	print ('Received: %s' % command)
	

	if '1' == command:
		message = " Comando ejecutado con éxito: Abrir Puerta 1 "
		time.sleep(1)
		telegram_bot.sendMessage (chat_id, message)
	
	if '2' == command:
		global tiempo
		if (time.time()-tiempo)>15 :
			message = " Comando ejecutado con éxito: Abrir Portón "
			time.sleep(1)
			telegram_bot.sendMessage (chat_id, message)
			tiempo=time.time()
		else:
			telegram_bot.sendMessage (chat_id, error_portón)

	if '1' != command:
		if '2' != command:
			telegram_bot.sendMessage (chat_id, bienvenida)
			telegram_bot.sendMessage (chat_id, comando_puerta_1)
			telegram_bot.sendMessage (chat_id, comando_portón)


telegram_bot = telepot.Bot('YOUR TELEGRAM BOT KEY')
print (telegram_bot.getMe())
MessageLoop(telegram_bot, action).run_as_thread()
print ('Up and Running....')

while 1:
	time.sleep(10)

