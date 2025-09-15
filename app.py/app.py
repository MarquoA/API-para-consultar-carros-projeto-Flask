from flask import Flask, jsonify, request

app = Flask(__name__)

# Lista de carros em memória.
carros = [
    {
        'placa': 'AAA-0000',
        'marca': 'Ford',
        'modelo': 'Focus',
        'ano': 2021
    },
    {
        'placa': 'AAA-0001',
        'marca': 'Chevrolet',
        'modelo': 'Onix',
        'ano': 2022
    },
    {
        'placa': 'AAA-0002',
        'marca': 'Volkswagen',
        'modelo': 'Gol',
        'ano': 2019
    }
]

@app.route('/carros', methods=['GET', 'POST']) # ai pro final da URL, tipo uma rota
def gerenciar_carros():
    if request.method == 'GET': # vai aceitar apenas o metodo get
        return jsonify({'carros': carros}) # consultar os carros

    elif request.method == 'POST':
        novo_carro = request.get_json() # vai criar um novo carro
        
        if 'placa' not in novo_carro:
            return jsonify({'message': 'A placa é obrigatória'}), 400 # se o usuario nao digitar a placa, retorna erro 400
        
        for carro in carros:
            if carro['placa'] == novo_carro['placa']:
                return jsonify({'message': 'Placa já cadastrada'}), 409 # verifica se a placa ja existe, se existir retorna erro 409

        carros.append(novo_carro)
        return jsonify({'message': 'Carro adicionado com sucesso', 'carro': novo_carro}), 201 # retorna o novo carro criado ao final da lista

@app.route('/carros/<string:placa>', methods=['GET', 'PUT', 'DELETE']) # metodos aceitos
def gerenciar_carro_por_placa(placa):
    carro_encontrado = None
    for carro in carros:
        if carro['placa'] == placa: # se o que o usuario digitou for igual a placa cadastrada da bom
            carro_encontrado = carro
            break

    if not carro_encontrado:
        return jsonify({'message': 'Carro não encontrado'}), 404 # se o carro não for encontrado, retorna erro 404

    if request.method == 'GET':
        return jsonify({'carro': carro_encontrado}) # buscar carro pela placa

    elif request.method == 'PUT': # metodo utilizado para atualizar a lista
        dados_atualizados = request.get_json() # pega os dados atualizados e convete o que o usuario digitou em json para uma biblioteca em python
        carro_encontrado.update(dados_atualizados)
        return jsonify({'message': 'Carro atualizado com sucesso', 'carro': carro_encontrado})

    elif request.method == 'DELETE':
        carros.remove(carro_encontrado) # deleta o carro da lista
        return jsonify({'message': 'Carro deletado com sucesso'})

if __name__ == '__main__':
    app.run(debug=True)