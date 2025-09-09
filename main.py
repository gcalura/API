from flask import Flask, request, make_response, jsonify


from bd import Carros


# Vai subir essa API localmente
app = Flask('carros')

#Metodo 1: Vizualização de Dados 'GET'

# O que esse método vai fazer
# Onde ele vai fazer

@app.route('/car', methods=['GET'])
def getcarros():
    return Carros


#Metodo 1.2 = Vizualização de dados por ID (GET)
@app.route('/car/<int:id_pam>', methods=['GET'])
def idcarros(id_pam):
    for carro in Carros:
        if carro.get('id') == id_pam:
            return jsonify(carro)

# Metodo 2: Criar novos registros (POST)
#Verificar os dados passados na requisição e armazenar na nossa base

@app.route('/car', methods=['POST'])
def criar_carro():
    carro = request.json
    Carros.append(carro)
    return make_response(
        jsonify(
            mensagem ='carro cadastrado com sucesso !!',
            carrinho = carro 
        )
    )

#Metodo 3 : Deletar Rgistros (DELETE)
@app.route('/car/<int:id_pam>', methods=['DELETE'])
def excluir_carro(id_pam):
    for indice, carro in enumerate(Carros):
        if carro.get('id') == id_pam:
            del Carros[indice]
            return jsonify(
                {'mensagem': "Carro excluído"}
            )
        
#Metodo 4: Editar os registros (PUT)
@app.route('/car/<int:id_pam>', methods=['PUT'])
def atualizar_carro(id_pam):
    carro_alterado = request.get_json()
    for indice, carro in enumerate(Carros):
        if carro.get('id') == id_pam:
            Carros[indice].update(carro_alterado)
            return jsonify (Carros[indice])



app.run(port= 5000, host='localhost', debug=True)

