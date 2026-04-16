from flask import Flask, request, jsonify
import uuid

app = Flask(__name__)

@app.route('/pedido', methods=['POST'])
def pedido():
    data = request.json

    produto = data.get('produto')
    valor = data.get('valor')
    usuario = data.get('usuario')

    if not produto or not valor or not usuario:
        return jsonify({'erro': 'Dados incompletos'}), 400

    pedido_id = str(uuid.uuid4())

    # Simulação pagamento
    if valor <= 0:
        return jsonify({'erro': 'Pagamento recusado'}), 400

    return jsonify({
        'mensagem': 'Pedido processado com sucesso',
        'pedido_id': pedido_id
    })

if __name__ == "__main__":
    app.run()