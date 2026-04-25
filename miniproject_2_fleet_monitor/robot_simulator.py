import rclpy
from rclpy.lifecycle import LifecycleNode, State, TransitionCallbackReturn
from tf2_ros import TransformBroadcaster
from geometry_msgs.msg import TransformStamped
import math

class RobotSimulator(LifecycleNode):
    def __init__(self):
        super().__init__('robot_simulator_1')
        self.br = TransformBroadcaster(self)
        self.timer = None

    def on_configure(self, state: State) -> TransitionCallbackReturn:
        self.get_logger().info("Configuring Robot Simulator...")
        return TransitionCallbackReturn.SUCCESS

    def on_activate(self, state: State) -> TransitionCallbackReturn:
        self.get_logger().info("Activating - Broadcasting TF...")
        self.timer = self.create_timer(0.1, self.publish_tf)
        return super().on_activate(state)

    def publish_tf(self):
        t = TransformStamped()
        t.header.stamp = self.get_clock().now().to_msg()
        t.header.frame_id = 'world'
        t.child_frame_id = self.get_name()
        now = self.get_clock().now().seconds_nanoseconds()[0]
        t.transform.translation.x = 2.0 * math.cos(now)
        t.transform.translation.y = 2.0 * math.sin(now)
        self.br.sendTransform(t)

def main():
    rclpy.init()
    node = RobotSimulator()
    rclpy.spin(node)
    rclpy.shutdown()
