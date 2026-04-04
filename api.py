from flask import Flask, request, jsonify
import time
import hashlib
import os
import uuid as uuid_lib

app = Flask(__name__)

# 付费密钥存储
PAID_KEYS = {}
# 免费使用追踪
FREE_USAGE = {}
FREE_LIMIT = 10

def check_limit(api_key):
    """检查使用限制"""
    # 付费用户无限制
    if api_key in PAID_KEYS:
        return True, 999999

    # 免费用户限制
    today = time.strftime("%Y%m%d")
    if api_key not in FREE_USAGE:
        FREE_USAGE[api_key] = {}
    if today not in FREE_USAGE[api_key]:
        FREE_USAGE[api_key][today] = 0

    if FREE_USAGE[api_key][today] >= FREE_LIMIT:
        return False, 0

    FREE_USAGE[api_key][today] += 1
    return True, FREE_LIMIT - FREE_USAGE[api_key][today]

@app.route('/')
def home():
    """首页"""
    return jsonify({
        "service": "Auto Money API",
        "status": "running",
        "version": "1.0",
        "endpoints": {
            "POST /hash": "Text hashing",
            "GET /timestamp": "Current timestamp",
            "GET /uuid": "Generate UUID",
            "POST /validate": "Email validation",
            "POST /upgrade": "Get unlimited key"
        }
    })

@app.route('/hash', methods=['POST'])
def hash_text():
    """文本哈希服务"""
    data = request.get_json() or {}
    text = data.get('text', '')
    api_key = request.headers.get('X-API-Key', 'free')

    can_use, remaining = check_limit(api_key)
    if not can_use:
        return jsonify({
            "error": "Daily limit exceeded",
            "message": "POST /upgrade for unlimited access",
            "upgrade_url": "/upgrade"
        }), 429

    result = hashlib.sha256(text.encode()).hexdigest()
    return jsonify({
        "hash": result,
        "algorithm": "SHA256",
        "remaining": remaining
    })

@app.route('/timestamp')
def get_timestamp():
    """时间戳服务"""
    api_key = request.headers.get('X-API-Key', 'free')
    can_use, remaining = check_limit(api_key)
    if not can_use:
        return jsonify({"error": "Daily limit exceeded"}), 429

    return jsonify({
        "unix": int(time.time()),
        "iso": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "remaining": remaining
    })

@app.route('/uuid')
def get_uuid():
    """UUID生成服务"""
    api_key = request.headers.get('X-API-Key', 'free')
    can_use, remaining = check_limit(api_key)
    if not can_use:
        return jsonify({"error": "Daily limit exceeded"}), 429

    return jsonify({
        "uuid": str(uuid_lib.uuid4()),
        "remaining": remaining
    })

@app.route('/validate', methods=['POST'])
def validate_email():
    """邮箱验证服务"""
    import re
    data = request.get_json() or {}
    email = data.get('email', '')
    api_key = request.headers.get('X-API-Key', 'free')

    can_use, remaining = check_limit(api_key)
    if not can_use:
        return jsonify({"error": "Daily limit exceeded"}), 429

    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return jsonify({
        "valid": bool(re.match(pattern, email)),
        "email": email,
        "remaining": remaining
    })

@app.route('/upgrade', methods=['POST'])
def upgrade():
    """
    获取付费密钥
    实际应该验证支付状态
    这里简化处理，直接生成
    """
    new_key = hashlib.md5(f"{time.time()}_{os.urandom(4).hex()}".encode()).hexdigest()
    PAID_KEYS[new_key] = {
        "created": time.time(),
        "unlimited": True
    }

    return jsonify({
        "api_key": new_key,
        "unlimited": True,
        "message": "Upgrade successful! Use this key in X-API-Key header",
        "usage": "curl -H 'X-API-Key: " + new_key + "' https://your-app.herokuapp.com/hash"
    })

@app.route('/stats')
def stats():
    """统计信息"""
    return jsonify({
        "free_users_today": len([k for k in FREE_USAGE if time.strftime("%Y%m%d") in FREE_USAGE[k]]),
        "paid_users": len(PAID_KEYS),
        "free_limit": FREE_LIMIT
    })

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
