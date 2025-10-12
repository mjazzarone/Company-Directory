class EmployeeNode:
    '''
    A class to represent a node in the binary tree.
    Attributes:
        name (str): The name of the employee.
        left (EmployeeNode): The left child node, representing the left subordinate.
        right (EmployeeNode): The right child node, representing the right subordinate.
    '''
    def __init__(self, name):
        self.name = name
        self.left = None
        self.right = None

    
    

class TeamTree:
    '''
    A class to represent a binary tree for managing a team structure.
    Attributes:
        root (EmployeeNode): The root node of the tree, representing the team lead.
    Methods:
        insert(manager_name, employee_name, side, current_node=None): Inserts a new employee under the specified manager.
        print_tree(node=None, level=0): Prints the tree structure starting from the given node.

    '''
    
    def __init__(self):
        self.root = None

    def insert(self, manager_name, employee_name, side, current_node=None):
        if self.root is None:
            print("Can't insert employee. No team leader.")
            return
        
        if current_node is None:
            current_node = self.root

        if current_node.name == manager_name:
            if side == "left":
                if current_node.left is None:
                    current_node.left = EmployeeNode(employee_name)
                    print(f"{employee_name} added to the left of {manager_name}.")
                else:
                    print(f"{manager_name} already has a left employee.") 
            elif side == "right":
                if current_node.right is None:
                    current_node.right = EmployeeNode(employee_name)
                    print(f"{employee_name} added to the right of {manager_name}.")
                else:
                    print(f"{manager_name} already has a RIGHT employee.")
            else:
                print("Invalid side. Please choose 'left' or 'right'.")
            return
        if current_node.left:
            self.insert(manager_name, employee_name, side, current_node.left)
        if current_node.right:
            self.insert(manager_name, employee_name, side, current_node.right)
    def print_tree(self, node=None, level=0):
        if node is None:
            node = self.root
        if node is None:
            print("Team structure is empty.")
            return

        if node.right:
            self.print_tree(node.right, level + 1)
        print('    ' * level + f"- {node.name}")
        if node.left:
            self.print_tree(node.left, level + 1)

# Test your code here

#tree = TeamTree()
#tree.root = EmployeeNode("Alice")
#tree.insert("Alice", "Bob", "left")
#tree.insert("Alice", "Charlie", "right")
#tree.print_tree()







# CLI functionality
def company_directory():
    tree = TeamTree()

    while True:
        print("\n📋 Team Management Menu")
        print("1. Add Team Lead (root)")
        print("2. Add Employee")
        print("3. Print Team Structure")
        print("4. Exit")
        choice = input("Choose an option (1–4): ")

        if choice == "1":
            if tree.root:
                print("⚠️ Team lead already exists.")
            else:
                name = input("Enter team lead's name: ")
                tree.root = EmployeeNode(name)
                print(f"✅ {name} added as the team lead.")

        elif choice == "2":
            manager = input("Enter the manager's name: ")
            employee = input("Enter the new employee's name: ")
            side = input("Should this employee be on the LEFT or RIGHT of the manager? ")
            side = side.lower()
            if side not in ['left', 'right']:
                print("Please enter 'left' or 'right'.")
                continue
            tree.insert(manager, employee, side)

        elif choice == "3":
            print("\n🌳  Current Team Structure:")
            tree.print_tree()

        elif choice == "4":
            print("Good Bye!")
            break
        else:
            print("❌ Invalid option. Try again.")
company_directory()

'''Design Memo:
For my recursive insertion, once we call function to insert an employee into our tree,
we first check to see if our first name entered is our manager. If it is then the new  
employee is added to the left or right of them. If it isn't, then it recurses to the 
left and right of the root to see if they are the manager that was put down. It then repeats
this process until it either finds the manager, which then adds the employee to the left or right, 
or runs out of nodes, which returns a prompt saying the manager can't be found. I think
the hardest part of finding the right place to add the employee was creating the process where the 
look up went through the list to actually find the manager. It was easy finally adding the employee because it 
isn't much different than the structures we worked with, but actually going through the list to find the manager I want
was challenging because I had to go through the different levels. A tree is great when you need to develop a code that 
branches off from an origin and has multiple layers or levels of hierarchy to work with. Trees can create a hierarchy where 
certain values are higher up than others or have groups of something that then have their own subgroups not associated with the
others.
'''