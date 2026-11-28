from fastapi import APIRouter, HTTPException, status
from app.schema.stundent_schema import studentCreate
from app.data.student_data import students

router = APIRouter()

#Home route
@router.get('/')
def home():
    return{'message: Student Course Registration API'}

# Task 1: Create a Student
@router.post('/student_create', status_code=status.HTTP_201_CREATED)
def create_student(student : studentCreate):

    # Check duplicate email
    for existing_student in students.values():
        if existing_student['email'].lower() == student.email.lower():
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail='Email already registered'
            )

    std_id = len(students)+1

    new_student = {
        'name': student.name,
        'email' : student.email,
        'department': student.department,
        'semester' : student.semester
    }
    
    students[std_id] = new_student
    
    return{
        'message': 'employee created successfully',
        'data': new_student
        }  


# Task 2: Retrieve Student Records        
@router.get('/student_list', status_code=status.HTTP_200_OK)
def student_list():
    return list(students.values())

#retrieve student by id
@router.get('/student_id/{std_id}', status_code=status.HTTP_200_OK)
def student_by_id(std_id : int):
    if std_id not in students:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Student not found')
    return students[std_id]

# Task 3: Update Student Information
@router.put('/student/{std_id}', status_code=status.HTTP_200_OK)
def student_update(std_id : int, student: studentCreate):

    if std_id not in students:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='user not found')

    update_std = {
        'id': std_id,
        'name': student.name,
        'email': student.email,
        'department': student.department,
        'semester': student.semester 
    }
    students[std_id] =  update_std

    return{         
        'message' : 'User info update sucessfully',
        'data': update_std
    }

# Task 4: Delete a Student
@router.delete('/student/{std_id}', status_code=status.HTTP_204_NO_CONTENT)
def delete_student(std_id: int):
    if std_id not in students:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Student not found')
    del students[std_id]
    return {'message': 'Student deleted successfully', 'status_code': status.HTTP_200_OK}

# 3. Bonus Challenges
# 1. **Search Students:** Create an endpoint that retrieves students belonging to a particular department.
@router.get('/student/department/{department}', status_code=status.HTTP_200_OK)
def search_students_by_department(department: str):
    filtered_students = [student for student in students.values() 
                         if student['department'].lower() == department.lower()]
    if not filtered_students:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='No students found in this department')
    return filtered_students

# 2. **Filter by Semester:** Allow users to retrieve students based on their semester.
@router.get('/student/semester/{semester}', status_code=status.HTTP_200_OK)
def filter_students_by_semester(semester: int):
    filtered_students = [student for student in students.values() 
                         if student['semester'] == semester]
    if not filtered_students:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='No students found in this semester')
    return filtered_students

# 3. **Prevent Invalid Data:** Ensure that semester numbers are within a reasonable range
@router.post('/student_create', status_code=status.HTTP_201_CREATED)
def create_student(student: studentCreate):
    if student.semester < 1 or student.semester > 8:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail='Invalid semester. Please enter a semester between 1 and 8.')

    std_id = len(students)+1

    new_student = {
        'name': student.name,
        'email' : student.email,
        'department': student.department,
        'semester' : student.semester
    }
    
    students[std_id] = new_student
    
    return{
        'message': 'employee created successfully',
        'data': new_student
        }  

#4. **Count Students:** Create an endpoint that returns the total number of registered students.
@router.get('/student/count', status_code=status.HTTP_200_OK)
def count_students():
    return {'count': len(students)}
