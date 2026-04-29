import pika

def enviar_evento(mensaje):
    try:
        connection = pika.BlockingConnection(
            pika.ConnectionParameters('localhost')
        )

        channel = connection.channel()
        channel.queue_declare(queue='eventos', durable=True)

        channel.basic_publish(
            exchange='',
            routing_key='eventos',
            body=mensaje,
            properties=pika.BasicProperties(
                delivery_mode=2
            )
        )

        print("Evento enviado:", mensaje)
        connection.close()

    except Exception as e:
        print("Error enviando evento:", e)