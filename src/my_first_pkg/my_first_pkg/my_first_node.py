import rclpy
from rclpy.node import Node
class Mynode(Node):
    def __init__(self):
        super().__init__("py_test")
        self.get_logger().info("Hello World")
def main(args=None):
    rclpy.init(args=args)
    node=Node("py_test")
    node.get_logger().info("Hello World")
    rclpy.spin(node)
    rclpy.shutdown()    
if __name__=="main":
    main()