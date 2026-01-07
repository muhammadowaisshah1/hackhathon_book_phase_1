---
sidebar_label: 'Chapter 2: ROS 2 Architecture'
title: 'Chapter 2: ROS 2 Architecture & Core Concepts'
---

# Chapter 2: ROS 2 Architecture & Core Concepts

## Understanding ROS 2 Fundamentals

ROS 2 (Robot Operating System 2) is the middleware framework that enables communication between different components of a robotic system. This chapter covers the essential architecture and concepts you need to understand for building Physical AI systems.

### ROS 2 Architecture Overview

ROS 2 is built on a distributed computing model using DDS (Data Distribution Service) as the underlying communication layer. This provides:

- **Decentralized Architecture**: No central master node
- **Real-time Support**: Deterministic communication
- **Security**: Built-in authentication and encryption
- **Scalability**: Supports large distributed systems

### Core Concepts

#### Nodes

Nodes are the fundamental units of computation in ROS 2. Each node performs a specific function and communicates with other nodes.

```python
import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class PhysicalAINode(Node):
    def __init__(self):
        super().__init__('physical_ai_node')
        
        # Create a publisher
        self.publisher = self.create_publisher(
            String, 
            'robot_status', 
            10
        )
        
        # Create a subscription
        self.subscription = self.create_subscription(
            String,
            'sensor_data',
            self.sensor_callback,
            10
        )
        
        # Create a timer for periodic publishing
        self.timer = self.create_timer(0.5, self.timer_callback)
        self.i = 0
        
        self.get_logger().info('Physical AI Node initialized')

    def sensor_callback(self, msg):
        self.get_logger().info(f'Received sensor data: {msg.data}')
        # Process sensor data for Physical AI applications

    def timer_callback(self):
        msg = String()
        msg.data = f'Robot status update: {self.i}'
        self.publisher.publish(msg)
        self.get_logger().info(f'Publishing: {msg.data}')
        self.i += 1

def main(args=None):
    rclpy.init(args=args)
    node = PhysicalAINode()
    
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
```

#### Topics and Messages

Topics enable publish-subscribe communication between nodes. Messages are the data structures exchanged.

Common message types for Physical AI:
- `sensor_msgs/Image` - Camera images
- `sensor_msgs/LaserScan` - LiDAR data
- `sensor_msgs/JointState` - Robot joint positions
- `geometry_msgs/Twist` - Velocity commands
- `nav_msgs/OccupancyGrid` - Map representation

#### Services

Services provide request-response communication:

```python
from example_interfaces.srv import AddTwoInts

class CalculatorService(Node):
    def __init__(self):
        super().__init__('calculator_service')
        self.srv = self.create_service(
            AddTwoInts, 
            'add_two_ints', 
            self.add_two_ints_callback
        )

    def add_two_ints_callback(self, request, response):
        response.sum = request.a + request.b
        self.get_logger().info(f'Returning {request.a} + {request.b} = {response.sum}')
        return response
```

#### Actions

Actions are used for long-running tasks with feedback:

```python
from rclpy.action import ActionServer
from example_interfaces.action import Fibonacci

class FibonacciActionServer(Node):
    def __init__(self):
        super().__init__('fibonacci_action_server')
        self._action_server = ActionServer(
            self,
            Fibonacci,
            'fibonacci',
            self.execute_callback)

    def execute_callback(self, goal_handle):
        self.get_logger().info('Executing goal...')
        
        feedback_msg = Fibonacci.Feedback()
        feedback_msg.sequence = [0, 1]
        
        for i in range(1, goal_handle.request.order):
            if goal_handle.is_cancel_requested:
                goal_handle.canceled()
                self.get_logger().info('Goal canceled')
                return Fibonacci.Result()
            
            feedback_msg.sequence.append(
                feedback_msg.sequence[i] + feedback_msg.sequence[i-1])
            
            goal_handle.publish_feedback(feedback_msg)
        
        goal_handle.succeed()
        result = Fibonacci.Result()
        result.sequence = feedback_msg.sequence
        self.get_logger().info(f'Result: {result.sequence}')
        
        return result
```

### Quality of Service (QoS) Settings

QoS settings determine how messages are delivered:

```python
from rclpy.qos import QoSProfile, ReliabilityPolicy, DurabilityPolicy

# For real-time sensor data
sensor_qos = QoSProfile(
    depth=10,
    reliability=ReliabilityPolicy.RELIABLE,
    durability=DurabilityPolicy.VOLATILE
)

# For critical commands
command_qos = QoSProfile(
    depth=1,
    reliability=ReliabilityPolicy.RELIABLE,
    durability=DurabilityPolicy.TRANSIENT_LOCAL
)
```

### Parameter System

Parameters allow runtime configuration:

```python
class ConfigurableNode(Node):
    def __init__(self):
        super().__init__('configurable_node')
        
        # Declare parameters
        self.declare_parameter('robot_speed', 0.5)
        self.declare_parameter('safety_threshold', 0.8)
        
        # Get parameter values
        self.speed = self.get_parameter('robot_speed').value
        self.threshold = self.get_parameter('safety_threshold').value
```

### Composition and Lifecycle Nodes

For complex systems, you can compose multiple nodes together or use lifecycle nodes for state management:

```python
from rclpy.lifecycle import LifecycleNode, TransitionCallbackReturn
from rclpy.lifecycle import State

class LifecyclePhysicalAINode(LifecycleNode):
    def __init__(self):
        super().__init__('lifecycle_physical_ai_node')
        self.pub = None
        self.timer = None

    def on_configure(self, state: State) -> TransitionCallbackReturn:
        self.pub = self.create_publisher(String, 'lifecycle_chatter', 10)
        self.get_logger().info('Configured')
        return TransitionCallbackReturn.SUCCESS

    def on_activate(self, state: State) -> TransitionCallbackReturn:
        self.timer = self.create_timer(1.0, self.timer_callback)
        self.get_logger().info('Activated')
        return super().on_activate(state)

    def timer_callback(self):
        msg = String()
        msg.data = 'Lifecycle node active'
        self.pub.publish(msg)
```

### Best Practices for Physical AI Systems

1. **Modularity**: Design nodes with single responsibilities
2. **Real-time Considerations**: Use appropriate QoS settings
3. **Error Handling**: Implement robust error handling
4. **Resource Management**: Properly clean up resources
5. **Logging**: Use appropriate logging levels
6. **Testing**: Write unit and integration tests

### Summary

ROS 2 provides the foundation for building complex Physical AI systems. Its distributed architecture, combined with rich communication patterns, enables the development of sophisticated robotic applications. Understanding these core concepts is essential for building reliable and maintainable Physical AI systems.

In the next chapter, we'll explore how to create and manage ROS 2 packages for your Physical AI projects.