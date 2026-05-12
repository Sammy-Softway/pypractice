import json
import os

if os.path.exists('tasks.json'):
    with open('tasks.json', 'r') as file:
        tasks = json.load(file)

else:
    tasks = []

def list_update():
    with open('tasks.json', 'w') as file:
        json.dump(tasks, file, indent=4)

def actions():
    print('To Do List')
    print('1. View Tasks')
    print('2. Add Tasks')
    print('3. Mark Tasks as Done')
    print('4. Delete Tasks')
    print('5. Exit')

def view():
    if not tasks:
        print('No task yet!')
        return
    else:
        print(tasks)

def add():
    todo = input('What task do you want to add?: ')
    tasks.append({len(tasks): todo, 'Done': False})
    list_update()
    print(f'You added {todo} successfully!')

def mark():
    view()
    try:
        index = int(input('Completed Task Number: '))
        if 0 <= index < len(tasks):
            tasks[index]['Done'] = True
            list_update()
            print('Task marked as done! ✅')
        else:
            print('Kindly choose a valid task option!')
    except ValueError:
        print('Please enter a valid number!')

def delete():
    view()
    try:
        index = int(input('Number of Task to Delete: '))
        if 0 <= index < len(tasks):
            remove = tasks.pop(index)
            list_update()
            print(f'{remove} is deleted successfully!')
        else:
            print('Kindly choose a valid task option!')
    except ValueError:
        print('Please enter a valid number!')


while True:
    actions()
    act = input('Choose what to do (1 - 5): ')

    if act == '1':
        view()

    elif act == '2':
        add()

    elif act == '3':
        mark()

    elif act == '4':
        delete()

    elif act == '5':
        print('Goodbye')
        break

    else:
            print('Invalid choice selected')
