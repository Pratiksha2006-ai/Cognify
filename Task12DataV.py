import matplotlib.pyplot as plt

students = ["Amit", "Riya", "Neha", "Rahul"]
marks = [80, 100, 90, 70]
plt.bar(students, marks)

plt.xlabel("Students")
plt.ylabel("Marks")
plt.title("Student Marks Visualization")

plt.show()
