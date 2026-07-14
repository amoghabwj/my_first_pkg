
# ROS 2 Python Hello World Node

## Aim

To create and execute a simple ROS 2 Python node that prints **"HELLO WORLD"** using the ROS 2 logging system.

## Prerequisites

- Ubuntu 24.04
- ROS 2 Jazzy Jalisco
- Python 3
- Colcon build tool

## Terminal Commands Used

### Verify Workspace

```bash
ls
cd src
pwd
```

### Create a Python Package

```bash
ros2 pkg create --build-type ament_python my_py_pkg
```

### Move into the Package

```bash
cd my_py_pkg
ls
```

### Build the Workspace

```bash
cd ~/ROS2_DAY1
colcon build
```

### Source the Workspace

```bash
source install/setup.bash
```

### Run the Node

```bash
ros2 run my_first_pkg py_node
```

---

## Python Code

```python
import rclpy
from rclpy.node import Node

class MyNode(Node):
    def __init__(self):
        super().__init__("py_test")
        self.get_logger().info("HELLO WORLD")

def main(args=None):
    rclpy.init(args=args)
    node = Node("py_test")
    node.get_logger().info("HELLO WORLD")
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == "__main__":
    main()
```

## Code Explanation

- `import rclpy` imports the ROS 2 Python client library.
- `Node` is imported to create a ROS 2 node.
- A class named `MyNode` is defined by inheriting from `Node`.
- The node is created with the name `py_test`.
- The logger prints the message **HELLO WORLD**.
- `rclpy.init()` initializes ROS 2 communication.
- `rclpy.spin(node)` keeps the node running until it is stopped.
- `rclpy.shutdown()` closes the ROS 2 system gracefully.

## Sample Output

```text
[INFO] [xxxxxxxx.xxxxxxxxx] [py_test]: HELLO WORLD
```

Press **Ctrl + C** to stop the node.

## Commands Used During Development

```bash
mkdir -p ~/ROS2_DAY1/src
cd ~/ROS2_DAY1
ls
cd src
pwd
ros2 pkg create --build-type ament_python my_first_pkg
cd my_first_pkg
ls
cd ~/ROS2_DAY1
colcon build
source install/setup.bash
ros2 run my_first_pkg py_node
```

---

## Result

A ROS 2 Python node was successfully created and executed. The node initialized correctly and displayed the message **HELLO WORLD** using the ROS 2 logging system.

