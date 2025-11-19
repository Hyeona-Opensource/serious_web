from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

member=[
    {'id': 1, 'ID':'tjgustj','PW':'1234'}
]

@app.route('/')
def home():
    return render_template('login.html')

@app.route('/login/', methods=['POST'])
def login():
    user_id = request.form['userid']
    user_pw = request.form['userpw']

    for m in member:
        if user_id == m['ID'] and user_pw == m['PW']:
            return redirect(url_for('userPage',id=m["id"]))
        
    return '<h1>로그인 실패! 아이디나 비밀번호를 확인하세요.</h1>'


@app.route('/user/<int:id>/')
def userPage(id):
    user = next((u for u in member if u['id']==id), None)

    if user:
        return f"환영합니다.{user['ID']}님!<br>여기는 당신의 페이지 입니다."
    else:
        return '존재하지 않는 사용자 입니다.'
if __name__=='__main__':
    app.run(debug=True)