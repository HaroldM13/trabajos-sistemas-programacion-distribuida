import pika
import asyncio

async def notificar(mensaje):
    await asyncio.sleep(1)
    print("Notificacion enviada:", mensaje)

async def registrar_log(mensaje):
    await asyncio.sleep(1)
    print("Log registrado:", mensaje)

def callback(ch, method, properties, body):
    mensaje = body.decode()
    print("Evento recibido:", mensaje)

    try:
        asyncio.run(procesar_evento(mensaje))
        ch.basic_ack(delivery_tag=method.delivery_tag)
    except Exception as e:
        print("Error:", e)

async def procesar_evento(mensaje):
    await asyncio.gather(
        notificar(mensaje),
        registrar_log(mensaje)
    )

connection = pika.BlockingConnection(
    pika.ConnectionParameters('localhost')
)

channel = connection.channel()

channel.queue_declare(queue='eventos', durable=True)

channel.basic_qos(prefetch_count=1)

channel.basic_consume(
    queue='eventos',
    on_message_callback=callback,
    auto_ack=False
)

print("Worker escuchando eventos...")
channel.start_consuming()