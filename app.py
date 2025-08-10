from flask import Flask, jsonify, request, flash
from models import Student, db
from config import Config

app = Flask(__name__)
app.config.from_object(Config)
db.init_app(app)

with app.app_context():
    db.create_all()

@app.route('/student', methods=['GET'])
def get_student_list():
    # Return student list
    students = Student.query.all()
    student_list = []
    for student in students:
        student_list.append({
            'id': student.id,
            'name': student.name,
            'email': student.email,
            'class_name': student.class_name,
            'admitted_at': student.admitted_at.isoformat(),
            'updated_at': student.updated_at.isoformat()
        })
    return jsonify(student_list)


@app.route('/student/<int:student_id>', methods=['GET'])
def get_student(student_id):
    # Return student details by ID
    student = Student.query.get_or_404(student_id)
    return jsonify({
        'id': student.id,
        'name': student.name,
        'email': student.email,
        'class_name': student.class_name,
        'admitted_at': student.admitted_at.isoformat(),
        'updated_at': student.updated_at.isoformat()
    })

@app.route('/student/create', methods=['POST'])
def create_student():
    data = request.get_json()  # read JSON body
    name = data.get('name')
    email = data.get('email')
    class_name = data.get('class_name')

    if not name or not email or not class_name:
        return jsonify({'error': 'Missing required fields'}), 400

    new_student = Student(name=name, email=email, class_name=class_name)
    db.session.add(new_student)
    try:
        db.session.commit()
        flash('Student created successfully!', 'success')
        return jsonify({
            'id': new_student.id,
            'name': new_student.name,
            'email': new_student.email,
            'class_name': new_student.class_name,
            'admitted_at': new_student.admitted_at.isoformat(),
            'updated_at': new_student.updated_at.isoformat()
        }), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 400
    
@app.route('/student/<int:student_id>', methods=['PUT'])
def update_student(student_id):
    # Update student details by ID
    pass

@app.route('/student/<int:student_id>', methods=['DELETE'])
def delete_student(student_id):
    # Delete student by ID
    pass

if __name__ == '__main__':
    app.run(debug=True)