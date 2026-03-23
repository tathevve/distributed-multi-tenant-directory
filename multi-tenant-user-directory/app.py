from flask import Flask, request, jsonify
from services import UserService
from db_router import DatabaseRouter

app = Flask(__name__)

@app.route('/register', methods=['POST'])
def register():
    data = request.json
    t_id = data.get('tenant_id')
    u_id = UserService.create_user(t_id, data['email'], data['name'])
    
    return jsonify({
        "status": "success",
        "user_id": u_id,
        "shard": DatabaseRouter.get_shard_index(t_id)
    })

@app.route('/user/<tenant_id>/<user_id>', methods=['GET'])
def get_user(tenant_id, user_id):
    user_data, source = UserService.get_user(tenant_id, user_id)
    return jsonify({
        "data": user_data,
        "source": source
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000)