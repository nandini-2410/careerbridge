from flask import Flask,request,send_from_directory,session,jsonify
from flask_mysqldb import MySQL
from flask_cors import CORS

app=Flask(__name__)

app.secret_key="careerbridge"

app.config['SESSION_COOKIE_SAMESITE']="Lax"
app.config['SESSION_COOKIE_SECURE']=False

CORS(app,supports_credentials=True)

app.config['MYSQL_HOST']='localhost'
app.config['MYSQL_USER']='root'
app.config['MYSQL_PASSWORD']='0142@Nkyc'
app.config['MYSQL_DB']='career_bridge'

mysql=MySQL(app)

# ---------- HTML ROUTES ----------

@app.route('/')
def home():
    return send_from_directory('public','website.html')

@app.route('/signup.html')
def signup_page():
    return send_from_directory('public','signup.html')

@app.route('/signin.html')
def signin_page():
    return send_from_directory('public','signin.html')

@app.route('/profile.html')
def profile_page():
    if 'user' not in session:
        return send_from_directory('public','signin.html')
    return send_from_directory('public','profile.html')

# ---------- SIGNUP ----------

@app.route('/signup',methods=['POST'])
def signup():
    data=request.json
    name=data['name']
    email=data['email']
    password=data['password']

    cur=mysql.connection.cursor()

    cur.execute("SELECT * FROM users WHERE email=%s",(email,))
    if cur.fetchone():
        return "User already exists"

    cur.execute("INSERT INTO users(name,email,password) VALUES(%s,%s,%s)",
    (name,email,password))
    mysql.connection.commit()

    return "Signup Success"

# ---------- SIGNIN ----------

@app.route('/signin',methods=['POST'])
def signin():

    data=request.json
    email=data['email']
    password=data['password']

    cur=mysql.connection.cursor()
    cur.execute("SELECT * FROM users WHERE email=%s AND password=%s",
    (email,password))

    user=cur.fetchone()

    if user:
        session['user']=user[0]
        return "Login Success"
    else:
        return "Invalid Credentials"

# ---------- CHECK LOGIN ----------



@app.route('/checklogin')
def checklogin():
    if 'user' in session:
        return "loggedin"
    return "notloggedin"

# ---------- USER DATA ----------

@app.route('/getuserdata')
def getuserdata():

    if 'user' not in session:
        return "notloggedin"

    cur=mysql.connection.cursor()
    cur.execute("SELECT name,email FROM users WHERE id=%s",(session['user'],))
    user=cur.fetchone()

    return jsonify({"name":user[0],"email":user[1]})

@app.route('/saveprofile',methods=['POST'])
def saveprofile():

    if 'user' not in session:
        return "Please Login"

    data=request.json

    cur=mysql.connection.cursor()

    # get name + email from users table
    cur.execute("SELECT name,email FROM users WHERE id=%s",(session['user'],))
    user=cur.fetchone()

    name=user[0]
    email=user[1]

    cur.execute("SELECT * FROM profile WHERE user_id=%s",(session['user'],))
    exist=cur.fetchone()

    if exist:

        cur.execute("""
        UPDATE profile SET
        education=%s,
        subjects=%s,
        goal=%s,
        domain=%s,
        skills=%s,
        interest=%s
        WHERE user_id=%s
        """,
        (data['education'],
        data['subjects'],
        data['goal'],
        data['domain'],
        data['skills'],
        data['interest'],
        session['user']))

    else:

        cur.execute("""
        INSERT INTO profile
        (user_id,email,full_name,education,subjects,goal,domain,skills,interest)
        VALUES(%s,%s,%s,%s,%s,%s,%s,%s,%s)
        """,
        (session['user'],
        email,
        name,
        data['education'],
        data['subjects'],
        data['goal'],
        data['domain'],
        data['skills'],
        data['interest']))

    mysql.connection.commit()

    return "Profile Saved"

@app.route('/getprofile')
def getprofile():

    if 'user' not in session:
        return "notloggedin"

    cur = mysql.connection.cursor()

    cur.execute(
        "SELECT education,subjects,goal,domain,skills,interest FROM profile WHERE user_id=%s",
        (session['user'],)
    )

    p = cur.fetchone()

    if p:
        return jsonify({
            "education":p[0],
            "subjects":p[1],
            "goal":p[2],
            "domain":p[3],
            "skills":p[4],
            "interest":p[5]
        })
    else:
        return "empty"

@app.route('/ai.html')
def ai_page():
    return send_from_directory('public','ai.html')
@app.route('/quiz.html')
def quiz_page():
    return send_from_directory('public','quiz.html')
@app.route('/result.html')
def result_page():
    return send_from_directory('public','result.html')

@app.route('/savePersonality',methods=['POST'])
def savePersonality():

    data=request.json

    cur=mysql.connection.cursor()

    cur.execute("""
    INSERT INTO personality_test
    (user_id,analytical,creative,practical,communication)
    VALUES(%s,%s,%s,%s,%s)
    """,
    (
    session['user'],
    data['analytical'],
    data['creative'],
    data['practical'],
    data['communication']
    ))

    mysql.connection.commit()

    return "saved"

@app.route('/saveAptitude',methods=['POST'])
def saveAptitude():

    data=request.json

    cur=mysql.connection.cursor()

    cur.execute("""
    INSERT INTO aptitude_test
    (user_id,logic_score,decision_score)
    VALUES(%s,%s,%s)
    """,
    (
    session['user'],
    data['logic'],
    data['decision']
    ))

    mysql.connection.commit()

    return "saved"

@app.route('/saveDomainScore',methods=['POST'])
def saveDomainScore():

    data=request.json
    score=data['score']
    domain=data['domain']

    if score>=12:
        level="Advanced"
    elif score>=7:
        level="Intermediate"
    else:
        level="Beginner"

    cur=mysql.connection.cursor()

    cur.execute("""
    INSERT INTO domain_test
    (user_id,domain,score,level)
    VALUES(%s,%s,%s,%s)
    """,
    (
    session['user'],
    domain,
    score,
    level
    ))

    mysql.connection.commit()

    return jsonify({"level":level})


@app.route('/recommendCourse')
def recommendCourse():

    uid=session['user']
    cur=mysql.connection.cursor()

    # STUDENT PERSONALITY
    cur.execute("""
    SELECT analytical,creative,practical
    FROM personality_test
    WHERE user_id=%s
    """,(uid,))
    p=cur.fetchone()

    # STUDENT APTITUDE
    cur.execute("""
    SELECT logic_score
    FROM aptitude_test
    WHERE user_id=%s
    """,(uid,))
    a=cur.fetchone()

    # DOMAIN KNOWLEDGE
    cur.execute("""
    SELECT domain,score
    FROM domain_test
    WHERE user_id=%s
    """,(uid,))
    d=cur.fetchone()

    domain=d[0]
    domainScore=d[1]

    # COURSE REQUIREMENTS
    cur.execute("""
    SELECT course_id,course_name,
    req_analytical,
    req_creative,
    req_practical,
    req_logic,
    req_domain
    FROM course_requirement
    WHERE domain=%s
    """,(domain,))
    courses=cur.fetchall()

    best=None
    bestMatch=0

    for c in courses:

        match=(
        1-abs(p[0]-c[2])/10 +
        1-abs(p[1]-c[3])/10 +
        1-abs(p[2]-c[4])/10 +
        1-abs(a[0]-c[5])/10 +
        1-abs(domainScore-c[6])/15
        )

        if match>bestMatch:
            bestMatch=match
            best=c

    return jsonify({
    "course":best[1],
    "domain":domain
    })

@app.route('/getRoadmap')
def getRoadmap():

    uid=session['user']
    cur=mysql.connection.cursor()

    cur.execute("""
    SELECT domain,level
    FROM domain_test
    WHERE user_id=%s
    """,(uid,))
    d=cur.fetchone()

    cur.execute("""
    SELECT step1,step2,step3,step4,step5
    FROM roadmap
    WHERE domain=%s AND level=%s
    """,(d[0],d[1]))

    r=cur.fetchone()

    return jsonify({
    "s1":r[0],
    "s2":r[1],
    "s3":r[2],
    "s4":r[3],
    "s5":r[4]
    })

# @app.route('/insertcourse.html')
# def insertcourse():
#     return send_from_directory('public','insert_course.html')

# @app.route('/addcourse',methods=['POST'])
# def addcourse():

#     data=request.json
#     cur=mysql.connection.cursor()

#     cur.execute("""
#     INSERT INTO courses
#     (course_name,domain,duration,difficulty,skills,tools,syllabus,career_outcome)
#     VALUES(%s,%s,%s,%s,%s,%s,%s,%s)
#     """,
#     (data['course_name'],
#     data['domain'],
#     data['duration'],
#     data['difficulty'],
#     data['skills'],
#     data['tools'],
#     data['syllabus'],
#     data['career_outcome']))

#     mysql.connection.commit()

#     return "Course Added Successfully"

@app.route('/analyseStudent',methods=['POST'])
def analyseStudent():

    data=request.json

    logic=data['logic']
    creativity=data['creativity']
    practice=data['practice']
    personality=data['personality']
    technical=data['technical']
    domainKnowledge=data['domainKnowledge']
    ability=data['ability']
    domain=data['domain']

    cur=mysql.connection.cursor()

    # STORE STUDENT ANALYSIS
    cur.execute("""
    INSERT INTO student_analysis
    (user_id,domain,ability,logic_score,
    creativity_score,practice_score,
    technical_score,personality_score,
    domain_knowledge_score)
    VALUES(%s,%s,%s,%s,%s,%s,%s,%s,%s)
    """,
    (1,domain,ability,logic,creativity,
    practice,technical,personality,
    domainKnowledge))

    mysql.connection.commit()

    # COURSE MATCHING ENGINE
    cur.execute("""
    SELECT course_name,course_level
    FROM course_dataset
    WHERE domain=%s
    ORDER BY 
    ABS(logic_level-%s)+
    ABS(creativity_level-%s)+
    ABS(practice_level-%s)+
    ABS(personality_level-%s)+
    ABS(technical_level-%s)+
    ABS(domain_knowledge_level-%s)
    LIMIT 5
    """,
    (domain,logic,creativity,practice,
    personality,technical,domainKnowledge))

    roadmap=cur.fetchall()

    return jsonify({
        "logic":logic,
        "creativity":creativity,
        "practice":practice,
        "personality":personality,
        "technical":technical,
        "domainKnowledge":domainKnowledge,
        "ability":ability,
        "roadmap":roadmap
    })


app.run(debug=True)
