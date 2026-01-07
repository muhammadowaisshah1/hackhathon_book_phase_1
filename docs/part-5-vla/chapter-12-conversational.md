---
sidebar_label: 'Chapter 12: Conversational Robotics with LLMs'
title: 'Chapter 12: Conversational Robotics with LLMs'
---

# Chapter 12: Conversational Robotics with LLMs

## Integrating Large Language Models with Robotics

The integration of Large Language Models (LLMs) with robotics enables sophisticated conversational interfaces that allow natural human-robot interaction. This chapter explores how to connect LLMs with robotic systems to create intelligent, responsive robots.

### LLM-Robot Integration Architecture

The integration of LLMs with robotics typically involves several layers:

1. **Natural Language Understanding (NLU)**: Converting speech to actionable commands
2. **Task Planning**: Breaking down high-level commands into executable actions
3. **Execution**: Carrying out the planned actions using robot controllers
4. **Perception**: Sensing the environment to inform decisions
5. **Natural Language Generation (NLG)**: Providing feedback to the user

### Setting Up LLM Integration

First, let's establish the basic infrastructure for connecting an LLM to a robot:

```python
#!/usr/bin/env python3

"""
LLM-Robot Integration Framework
"""

import rclpy
from rclpy.node import Node
from std_msgs.msg import String
from geometry_msgs.msg import Pose, Point
from sensor_msgs.msg import Image, PointCloud2
from cv_bridge import CvBridge
import openai
import json
import numpy as np
import re
from typing import Dict, List, Tuple, Optional


class LLMRobotInterface(Node):
    def __init__(self):
        super().__init__('llm_robot_interface')
        
        # Initialize OpenAI client
        # Note: You'll need to set your API key in environment variable OPENAI_API_KEY
        self.client = openai.OpenAI()
        
        # Create subscribers
        self.speech_sub = self.create_subscription(
            String,
            '/user_speech',
            self.speech_callback,
            10
        )
        
        self.vision_sub = self.create_subscription(
            Image,
            '/camera/color/image_raw',
            self.vision_callback,
            10
        )
        
        self.pointcloud_sub = self.create_subscription(
            PointCloud2,
            '/camera/depth/color/points',
            self.pointcloud_callback,
            10
        )
        
        # Create publishers
        self.response_pub = self.create_publisher(String, '/robot_response', 10)
        self.command_pub = self.create_publisher(String, '/robot_command', 10)
        self.navigation_pub = self.create_publisher(Pose, '/move_base_simple/goal', 10)
        
        # Initialize components
        self.bridge = CvBridge()
        self.current_scene_description = ""
        self.robot_capabilities = self.define_robot_capabilities()
        self.conversation_history = []
        
        # Robot state
        self.robot_position = np.array([0.0, 0.0, 0.0])
        self.robot_orientation = np.array([0.0, 0.0, 0.0, 1.0])  # quaternion
        
        self.get_logger().info('LLM-Robot Interface initialized')

    def define_robot_capabilities(self) -> Dict:
        """Define what the robot can do."""
        return {
            "navigation": {
                "description": "Move to specified locations",
                "actions": ["go to", "move to", "navigate to", "walk to"],
                "parameters": ["location", "coordinates"]
            },
            "manipulation": {
                "description": "Pick up, place, or manipulate objects",
                "actions": ["pick up", "grasp", "take", "place", "put", "move"],
                "parameters": ["object", "destination"]
            },
            "perception": {
                "description": "Detect and recognize objects in the environment",
                "actions": ["find", "locate", "see", "look for", "identify"],
                "parameters": ["object", "location"]
            },
            "communication": {
                "description": "Speak, listen, and respond to users",
                "actions": ["say", "speak", "tell", "answer", "respond"],
                "parameters": ["message", "question"]
            },
            "inspection": {
                "description": "Examine objects or areas in detail",
                "actions": ["inspect", "examine", "check", "look at"],
                "parameters": ["target"]
            }
        }

    def speech_callback(self, msg):
        """Process user speech input."""
        user_input = msg.data
        self.get_logger().info(f'User said: {user_input}')
        
        # Process the input with LLM
        response = self.process_with_llm(user_input)
        
        # Publish response
        response_msg = String()
        response_msg.data = response
        self.response_pub.publish(response_msg)
        
        # Execute any commands
        self.execute_parsed_commands(response)

    def vision_callback(self, msg):
        """Process visual input."""
        try:
            # Convert image for potential analysis
            cv_image = self.bridge.imgmsg_to_cv2(msg, desired_encoding='bgr8')
            
            # In a real implementation, you would:
            # - Run object detection
            # - Extract scene information
            # - Update internal world model
            
            # For this example, we'll just acknowledge the image
            self.get_logger().debug('Processed visual input')
            
        except Exception as e:
            self.get_logger().error(f'Error processing vision: {e}')

    def pointcloud_callback(self, msg):
        """Process 3D point cloud data."""
        # In a real implementation, you would:
        # - Segment objects in 3D space
        # - Build spatial map
        # - Update object locations
        
        self.get_logger().debug('Processed point cloud data')

    def process_with_llm(self, user_input: str) -> str:
        """Process user input with LLM and generate response."""
        # Create a prompt that includes robot context
        prompt = self.create_contextual_prompt(user_input)
        
        try:
            # Call the LLM
            completion = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": self.get_system_prompt()},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.3,
                max_tokens=500
            )
            
            response = completion.choices[0].message.content.strip()
            
            # Update conversation history
            self.conversation_history.append({"role": "user", "content": user_input})
            self.conversation_history.append({"role": "assistant", "content": response})
            
            # Keep only last 10 exchanges to manage context length
            if len(self.conversation_history) > 20:
                self.conversation_history = self.conversation_history[-20:]
            
            return response
            
        except Exception as e:
            self.get_logger().error(f'LLM processing error: {e}')
            return "I'm sorry, I encountered an error processing your request."

    def create_contextual_prompt(self, user_input: str) -> str:
        """Create a contextual prompt for the LLM."""
        context = f"""
        Robot Capabilities:
        {json.dumps(self.robot_capabilities, indent=2)}
        
        Current Robot State:
        - Position: {self.robot_position}
        - Orientation: {self.robot_orientation}
        - Environment: {self.current_scene_description}
        
        User Input: {user_input}
        
        Please provide a response that:
        1. Acknowledges the user's request
        2. Determines if the robot can fulfill the request
        3. If yes, provide the specific action to take in JSON format
        4. If no, explain why and suggest alternatives
        5. Keep responses natural and conversational
        """
        
        return context

    def get_system_prompt(self) -> str:
        """Get the system prompt for the LLM."""
        return """
        You are an intelligent interface for a humanoid robot. Your role is to:
        1. Understand natural language requests from users
        2. Determine if the robot can perform the requested action
        3. If possible, provide the specific action in JSON format
        4. If not possible, explain why and suggest alternatives
        5. Maintain a helpful, polite, and natural conversation style
        
        When providing actions, use this JSON format:
        {
            "action": "action_type",
            "parameters": {
                "param1": "value1",
                "param2": "value2"
            },
            "explanation": "Brief explanation of what you're doing"
        }
        
        Available actions: navigation, manipulation, perception, communication, inspection
        
        Respond naturally but include action JSON when appropriate.
        """

    def execute_parsed_commands(self, response: str):
        """Parse and execute commands from LLM response."""
        try:
            # Extract JSON from response (there might be text before/after)
            json_match = re.search(r'\{.*\}', response, re.DOTALL)
            if json_match:
                json_str = json_match.group()
                command = json.loads(json_str)
                
                action = command.get('action')
                params = command.get('parameters', {})
                
                self.execute_action(action, params)
            else:
                # If no JSON found, treat as speech response
                self.speak_response(response)
                
        except json.JSONDecodeError:
            # If JSON parsing fails, treat as speech response
            self.speak_response(response)
        except Exception as e:
            self.get_logger().error(f'Error executing commands: {e}')

    def execute_action(self, action: str, parameters: Dict):
        """Execute a specific action."""
        if action == 'navigation':
            self.execute_navigation(parameters)
        elif action == 'manipulation':
            self.execute_manipulation(parameters)
        elif action == 'perception':
            self.execute_perception(parameters)
        elif action == 'communication':
            self.execute_communication(parameters)
        elif action == 'inspection':
            self.execute_inspection(parameters)
        else:
            self.get_logger().warn(f'Unknown action: {action}')

    def execute_navigation(self, params: Dict):
        """Execute navigation command."""
        location = params.get('location', params.get('coordinates'))
        
        if location:
            # In a real implementation, you would:
            # 1. Parse the location description
            # 2. Convert to coordinates
            # 3. Plan and execute navigation
            
            # For this example, we'll use a simple coordinate system
            if isinstance(location, str):
                # Try to parse common location names
                coords = self.parse_location_name(location)
            else:
                coords = location
            
            if coords:
                pose_msg = Pose()
                pose_msg.position.x = float(coords[0])
                pose_msg.position.y = float(coords[1])
                pose_msg.position.z = float(coords[2]) if len(coords) > 2 else 0.0
                # Set orientation to face forward
                pose_msg.orientation.z = 0.0
                pose_msg.orientation.w = 1.0
                
                self.navigation_pub.publish(pose_msg)
                self.get_logger().info(f'Navigating to: {coords}')
            else:
                self.get_logger().warn(f'Could not parse location: {location}')
        else:
            self.get_logger().warn('No location specified for navigation')

    def execute_manipulation(self, params: Dict):
        """Execute manipulation command."""
        obj = params.get('object')
        dest = params.get('destination')
        
        if obj:
            # In a real implementation, you would:
            # 1. Locate the object
            # 2. Plan grasp
            # 3. Execute manipulation
            
            command_msg = String()
            command_msg.data = f"manipulate_object:{obj}:{dest}"
            self.command_pub.publish(command_msg)
            
            self.get_logger().info(f'Attempting to manipulate: {obj}')
        else:
            self.get_logger().warn('No object specified for manipulation')

    def execute_perception(self, params: Dict):
        """Execute perception command."""
        obj = params.get('object')
        location = params.get('location')
        
        if obj:
            # In a real implementation, you would:
            # 1. Search for the object
            # 2. Report findings
            
            command_msg = String()
            command_msg.data = f"perceive_object:{obj}:{location}"
            self.command_pub.publish(command_msg)
            
            self.get_logger().info(f'Looking for: {obj}')
        else:
            self.get_logger().warn('No object specified for perception')

    def execute_communication(self, params: Dict):
        """Execute communication command."""
        message = params.get('message', params.get('question'))
        
        if message:
            self.speak_response(message)
        else:
            self.get_logger().warn('No message specified for communication')

    def execute_inspection(self, params: Dict):
        """Execute inspection command."""
        target = params.get('target')
        
        if target:
            command_msg = String()
            command_msg.data = f"inspect:{target}"
            self.command_pub.publish(command_msg)
            
            self.get_logger().info(f'Inspecting: {target}')
        else:
            self.get_logger().warn('No target specified for inspection')

    def parse_location_name(self, location_name: str) -> Optional[List[float]]:
        """Parse common location names to coordinates."""
        # Define common locations in the environment
        locations = {
            'kitchen': [2.0, 1.0, 0.0],
            'living room': [0.0, 0.0, 0.0],
            'bedroom': [-1.0, 1.0, 0.0],
            'office': [1.0, -1.0, 0.0],
            'entrance': [0.0, 2.0, 0.0],
            'here': self.robot_position.tolist(),
            'current location': self.robot_position.tolist()
        }
        
        # Normalize the location name
        normalized = location_name.lower().strip()
        
        # Check for exact matches first
        if normalized in locations:
            return locations[normalized]
        
        # Check for partial matches
        for loc_name, coords in locations.items():
            if normalized in loc_name or loc_name in normalized:
                return coords
        
        # If no match found, return None
        return None

    def speak_response(self, response: str):
        """Publish response for text-to-speech."""
        # Remove JSON part if present for speech
        clean_response = re.sub(r'\{.*\}', '', response).strip()
        
        if clean_response:
            response_msg = String()
            response_msg.data = clean_response
            self.response_pub.publish(response_msg)
            
            self.get_logger().info(f'Speaking: {clean_response}')


def main(args=None):
    rclpy.init(args=args)
    llm_interface = LLMRobotInterface()
    
    try:
        rclpy.spin(llm_interface)
    except KeyboardInterrupt:
        pass
    finally:
        llm_interface.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
```

### Advanced LLM Integration with Memory

For more sophisticated interactions, we need to implement memory and context management:

```python
#!/usr/bin/env python3

"""
Advanced LLM Integration with Memory and Context Management
"""

import rclpy
from rclpy.node import Node
from std_msgs.msg import String
from geometry_msgs.msg import Pose
from sensor_msgs.msg import Image, PointCloud2
from cv_bridge import CvBridge
import openai
import json
import numpy as np
import sqlite3
import pickle
import hashlib
from datetime import datetime, timedelta
from typing import Dict, List, Tuple, Optional, Any


class AdvancedLLMInterface(Node):
    def __init__(self):
        super().__init__('advanced_llm_interface')
        
        # Initialize OpenAI client
        self.client = openai.OpenAI()
        
        # Create subscribers and publishers
        self.speech_sub = self.create_subscription(
            String,
            '/user_speech',
            self.speech_callback,
            10
        )
        
        self.vision_sub = self.create_subscription(
            Image,
            '/camera/color/image_raw',
            self.vision_callback,
            10
        )
        
        self.response_pub = self.create_publisher(String, '/robot_response', 10)
        self.command_pub = self.create_publisher(String, '/robot_command', 10)
        self.navigation_pub = self.create_publisher(Pose, '/move_base_simple/goal', 10)
        
        # Initialize components
        self.bridge = CvBridge()
        
        # Initialize memory system
        self.memory_db = self.initialize_memory_database()
        self.long_term_memory = {}
        self.short_term_memory = []
        self.episodic_memory = []
        
        # Robot context
        self.robot_capabilities = self.define_robot_capabilities()
        self.robot_state = {
            'position': [0.0, 0.0, 0.0],
            'battery_level': 0.85,
            'current_task': None,
            'last_interaction': None
        }
        
        # Conversation management
        self.conversation_context = {
            'current_topic': None,
            'participants': [],
            'session_start': datetime.now()
        }
        
        # Initialize with some default memories
        self.initialize_default_memories()
        
        self.get_logger().info('Advanced LLM Interface initialized')

    def initialize_memory_database(self):
        """Initialize SQLite database for memory storage."""
        conn = sqlite3.connect('robot_memory.db')
        cursor = conn.cursor()
        
        # Create tables for different types of memory
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS episodic_memory (
                id INTEGER PRIMARY KEY,
                timestamp DATETIME,
                event_type TEXT,
                content TEXT,
                importance REAL,
                embedding BLOB
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS semantic_memory (
                id INTEGER PRIMARY KEY,
                category TEXT,
                entity TEXT,
                attributes TEXT,
                last_accessed DATETIME,
                access_count INTEGER DEFAULT 1
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS procedural_memory (
                id INTEGER PRIMARY KEY,
                task_name TEXT,
                steps TEXT,
                success_rate REAL,
                last_executed DATETIME
            )
        ''')
        
        conn.commit()
        return conn

    def define_robot_capabilities(self) -> Dict:
        """Define robot capabilities with detailed descriptions."""
        return {
            "locomotion": {
                "description": "Moving around the environment",
                "actions": ["navigate", "go to", "move to", "walk", "drive"],
                "constraints": ["obstacle_free_path", "within_operational_area"],
                "success_indicators": ["reached_destination", "path_clear"]
            },
            "manipulation": {
                "description": "Handling and moving objects",
                "actions": ["grasp", "pick up", "place", "move", "assemble", "disassemble"],
                "constraints": ["object_graspable", "within_reach", "sufficient_space"],
                "success_indicators": ["object_grasped", "object_placed", "task_completed"]
            },
            "perception": {
                "description": "Sensing and understanding the environment",
                "actions": ["detect", "recognize", "track", "measure", "analyze"],
                "constraints": ["sensor_range", "visibility_conditions"],
                "success_indicators": ["object_detected", "scene_understood", "data_acquired"]
            },
            "communication": {
                "description": "Interacting with humans and other agents",
                "actions": ["speak", "listen", "gesture", "express", "acknowledge"],
                "constraints": ["audio_quality", "attention_focus"],
                "success_indicators": ["message_delivered", "understanding_confirmed"]
            },
            "cognition": {
                "description": "Reasoning and decision making",
                "actions": ["plan", "decide", "infer", "predict", "remember"],
                "constraints": ["computational_resources", "time_limits"],
                "success_indicators": ["plan_generated", "decision_made", "problem_solved"]
            }
        }

    def initialize_default_memories(self):
        """Initialize with some default memories."""
        # Add default semantic memories
        default_semantic = [
            ("user_preferences", "john", '{"likes": ["coffee", "books"], "dislikes": ["loud_noises"]}'),
            ("environment", "layout", '{"rooms": ["kitchen", "living_room", "bedroom"], "connections": [["kitchen", "living_room"], ["living_room", "bedroom"]]}'),
            ("procedures", "greeting", '{"steps": ["detect_person", "orient_towards", "speak_greeting", "await_response"]}')
        ]
        
        cursor = self.memory_db.cursor()
        for category, entity, attributes in default_semantic:
            cursor.execute(
                "INSERT OR REPLACE INTO semantic_memory (category, entity, attributes, last_accessed) VALUES (?, ?, ?, ?)",
                (category, entity, attributes, datetime.now())
            )
        
        self.memory_db.commit()

    def speech_callback(self, msg):
        """Process user speech with full memory integration."""
        user_input = msg.data
        self.get_logger().info(f'User said: {user_input}')
        
        # Retrieve relevant memories
        relevant_memories = self.retrieve_relevant_memories(user_input)
        
        # Process with LLM using context and memories
        response = self.process_with_memory_augmented_llm(user_input, relevant_memories)
        
        # Store the interaction in memory
        self.store_interaction(user_input, response)
        
        # Publish response
        response_msg = String()
        response_msg.data = response
        self.response_pub.publish(response_msg)
        
        # Execute any commands
        self.execute_parsed_commands(response)

    def retrieve_relevant_memories(self, query: str) -> List[Dict]:
        """Retrieve relevant memories based on the query."""
        cursor = self.memory_db.cursor()
        
        # Retrieve episodic memories (recent events)
        cursor.execute('''
            SELECT content, importance FROM episodic_memory 
            WHERE timestamp > ? AND importance > 0.3
            ORDER BY importance DESC LIMIT 5
        ''', (datetime.now() - timedelta(hours=24),))
        
        episodic_results = [
            {"type": "episodic", "content": row[0], "importance": row[1]}
            for row in cursor.fetchall()
        ]
        
        # Retrieve semantic memories (facts and knowledge)
        cursor.execute('''
            SELECT entity, attributes FROM semantic_memory 
            WHERE category IN ('user_preferences', 'environment', 'capabilities')
            ORDER BY access_count DESC LIMIT 5
        ''')
        
        semantic_results = [
            {"type": "semantic", "entity": row[0], "attributes": row[1]}
            for row in cursor.fetchall()
        ]
        
        # Combine and return relevant memories
        return episodic_results + semantic_results

    def process_with_memory_augmented_llm(self, user_input: str, memories: List[Dict]) -> str:
        """Process user input with memory-augmented LLM."""
        # Create augmented prompt with memories
        augmented_prompt = self.create_memory_augmented_prompt(user_input, memories)
        
        try:
            completion = self.client.chat.completions.create(
                model="gpt-4-turbo",  # Using more capable model for complex reasoning
                messages=[
                    {"role": "system", "content": self.get_memory_augmented_system_prompt()},
                    {"role": "user", "content": augmented_prompt}
                ],
                temperature=0.4,
                max_tokens=800,
                functions=[
                    {
                        "name": "execute_robot_action",
                        "description": "Execute a specific action with the robot",
                        "parameters": {
                            "type": "object",
                            "properties": {
                                "action": {"type": "string", "enum": ["navigate", "grasp", "speak", "perceive", "inspect"]},
                                "parameters": {"type": "object"},
                                "confidence": {"type": "number", "minimum": 0, "maximum": 1}
                            },
                            "required": ["action", "parameters", "confidence"]
                        }
                    }
                ],
                function_call="auto"
            )
            
            # Handle function calling for robot actions
            if completion.choices[0].finish_reason == "function_call":
                function_call = completion.choices[0].message.function_call
                return self.handle_function_call(function_call)
            else:
                response = completion.choices[0].message.content.strip()
                return response
                
        except Exception as e:
            self.get_logger().error(f'Advanced LLM processing error: {e}')
            return "I'm sorry, I had trouble processing your request. Could you please rephrase it?"

    def create_memory_augmented_prompt(self, user_input: str, memories: List[Dict]) -> str:
        """Create a prompt augmented with relevant memories."""
        memory_context = ""
        if memories:
            memory_context = "Relevant memories:\n"
            for i, mem in enumerate(memories):
                if mem['type'] == 'episodic':
                    memory_context += f"- Recent event {i+1}: {mem['content']} (importance: {mem['importance']})\n"
                elif mem['type'] == 'semantic':
                    memory_context += f"- Fact {i+1}: {mem['entity']} - {mem['attributes']}\n"
        
        prompt = f"""
        {memory_context}
        
        Current Robot State:
        - Position: {self.robot_state['position']}
        - Battery Level: {self.robot_state['battery_level']:.0%}
        - Current Task: {self.robot_state['current_task'] or 'None'}
        
        Robot Capabilities:
        {json.dumps(self.robot_capabilities, indent=2)}
        
        User Input: {user_input}
        
        Please provide a helpful response that takes into account the relevant memories and current state.
        If the user is requesting an action that the robot can perform, use the execute_robot_action function.
        """
        
        return prompt

    def get_memory_augmented_system_prompt(self) -> str:
        """Get system prompt for memory-augmented LLM."""
        return """
        You are an intelligent interface for a humanoid robot with access to memory systems. Your role is to:
        1. Understand natural language requests from users
        2. Consider relevant memories when formulating responses
        3. Determine if the robot can perform requested actions
        4. Use the execute_robot_action function for robot commands when appropriate
        5. Maintain context across conversations
        6. Be helpful, natural, and safe in all interactions
        
        When you need the robot to perform an action, use the execute_robot_action function with:
        - action: The specific action to take
        - parameters: Necessary parameters for the action
        - confidence: Your confidence level (0.0-1.0) that this is the correct action
        
        Remember to consider the robot's current state and capabilities.
        """

    def handle_function_call(self, function_call) -> str:
        """Handle function calls from LLM."""
        try:
            args = json.loads(function_call.arguments)
            action = args['action']
            params = args['parameters']
            confidence = args.get('confidence', 0.5)
            
            if confidence > 0.3:  # Only execute if reasonably confident
                self.execute_action(action, params)
                return f"OK, I'm performing the action: {action} with parameters {params}"
            else:
                return f"I considered performing {action} but my confidence was low ({confidence:.2f}). Could you clarify?"
                
        except Exception as e:
            self.get_logger().error(f'Error handling function call: {e}')
            return "I had trouble processing that request. Could you try rephrasing?"

    def store_interaction(self, user_input: str, response: str):
        """Store the interaction in memory."""
        cursor = self.memory_db.cursor()
        
        # Store as episodic memory
        importance = self.estimate_importance(user_input, response)
        
        cursor.execute('''
            INSERT INTO episodic_memory (timestamp, event_type, content, importance)
            VALUES (?, ?, ?, ?)
        ''', (datetime.now(), 'conversation', f"User: {user_input} | Robot: {response}", importance))
        
        self.memory_db.commit()
        
        # Update last interaction
        self.robot_state['last_interaction'] = datetime.now()

    def estimate_importance(self, user_input: str, response: str) -> float:
        """Estimate the importance of an interaction."""
        # Simple importance estimation based on keywords
        important_keywords = [
            'emergency', 'help', 'danger', 'urgent', 'important',
            'remember', 'schedule', 'appointment', 'name', 'personal'
        ]
        
        text = (user_input + " " + response).lower()
        importance = 0.1  # Base importance
        
        for keyword in important_keywords:
            if keyword in text:
                importance += 0.2
        
        # Increase importance for longer interactions
        if len(text.split()) > 20:
            importance += 0.1
        
        return min(importance, 1.0)  # Cap at 1.0

    def execute_action(self, action: str, parameters: Dict):
        """Execute a specific robot action."""
        if action == 'navigate':
            self.execute_navigation(parameters)
        elif action == 'grasp':
            self.execute_manipulation(parameters)
        elif action == 'speak':
            self.execute_communication(parameters)
        elif action == 'perceive':
            self.execute_perception(parameters)
        elif action == 'inspect':
            self.execute_inspection(parameters)
        else:
            self.get_logger().warn(f'Unknown action: {action}')

    def execute_navigation(self, params: Dict):
        """Execute navigation with safety checks."""
        destination = params.get('destination', params.get('location'))
        
        if destination:
            # Check if destination is valid and reachable
            if self.is_valid_destination(destination):
                # Convert destination to coordinates
                coords = self.convert_to_coordinates(destination)
                
                if coords:
                    pose_msg = Pose()
                    pose_msg.position.x = float(coords[0])
                    pose_msg.position.y = float(coords[1])
                    pose_msg.position.z = float(coords[2]) if len(coords) > 2 else 0.0
                    pose_msg.orientation.w = 1.0  # Face forward
                    
                    self.navigation_pub.publish(pose_msg)
                    self.robot_state['current_task'] = f'navigating_to_{destination}'
                    self.get_logger().info(f'Navigating to: {destination} ({coords})')
                else:
                    self.get_logger().warn(f'Could not convert destination: {destination}')
            else:
                self.get_logger().warn(f'Destination not valid: {destination}')
        else:
            self.get_logger().warn('No destination specified for navigation')

    def is_valid_destination(self, destination: str) -> bool:
        """Check if destination is valid."""
        # In a real implementation, check against map and constraints
        # For now, just check if it's not empty
        return bool(destination.strip())

    def convert_to_coordinates(self, location_name: str) -> Optional[List[float]]:
        """Convert location name to coordinates."""
        # This would normally interface with a map system
        # For this example, use predefined locations
        locations = {
            'kitchen': [2.0, 1.0, 0.0],
            'living room': [0.0, 0.0, 0.0],
            'bedroom': [-1.0, 1.0, 0.0],
            'office': [1.0, -1.0, 0.0],
            'entrance': [0.0, 2.0, 0.0],
            'charging station': [-2.0, 0.0, 0.0]
        }
        
        normalized = location_name.lower().strip()
        return locations.get(normalized)

    def execute_manipulation(self, params: Dict):
        """Execute manipulation with safety checks."""
        obj = params.get('object')
        action = params.get('manipulation_action', 'grasp')
        
        if obj:
            # Check if object is graspable
            if self.is_graspable_object(obj):
                command_msg = String()
                command_msg.data = f"manipulate_{action}:{obj}"
                self.command_pub.publish(command_msg)
                
                self.robot_state['current_task'] = f'manipulating_{obj}'
                self.get_logger().info(f'Attempting to {action} object: {obj}')
            else:
                self.get_logger().warn(f'Object not graspable: {obj}')
        else:
            self.get_logger().warn('No object specified for manipulation')

    def is_graspable_object(self, obj_name: str) -> bool:
        """Check if object is graspable."""
        # In a real implementation, check object database
        # For now, assume most named objects are graspable
        return len(obj_name.strip()) > 0

    def execute_communication(self, params: Dict):
        """Execute communication action."""
        message = params.get('message')
        
        if message:
            response_msg = String()
            response_msg.data = str(message)
            self.response_pub.publish(response_msg)
            
            self.get_logger().info(f'Speaking: {message}')
        else:
            self.get_logger().warn('No message specified for communication')

    def execute_perception(self, params: Dict):
        """Execute perception action."""
        target = params.get('target', params.get('object'))
        
        if target:
            command_msg = String()
            command_msg.data = f"perceive:{target}"
            self.command_pub.publish(command_msg)
            
            self.get_logger().info(f'Perceiving: {target}')
        else:
            self.get_logger().warn('No target specified for perception')

    def execute_inspection(self, params: Dict):
        """Execute inspection action."""
        target = params.get('target')
        
        if target:
            command_msg = String()
            command_msg.data = f"inspect:{target}"
            self.command_pub.publish(command_msg)
            
            self.get_logger().info(f'Inspecting: {target}')
        else:
            self.get_logger().warn('No target specified for inspection')

    def vision_callback(self, msg):
        """Process visual input and update semantic memory."""
        try:
            # In a real implementation, you would:
            # 1. Run object detection
            # 2. Update object locations in memory
            # 3. Detect changes in environment
            
            # For this example, just acknowledge the input
            self.get_logger().debug('Processed visual input for memory updates')
            
        except Exception as e:
            self.get_logger().error(f'Error processing vision: {e}')


def main(args=None):
    rclpy.init(args=args)
    advanced_interface = AdvancedLLMInterface()
    
    try:
        rclpy.spin(advanced_interface)
    except KeyboardInterrupt:
        pass
    finally:
        # Close database connection
        advanced_interface.memory_db.close()
        advanced_interface.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
```

### Vision-Language Integration

Combining vision and language for more sophisticated understanding:

```python
#!/usr/bin/env python3

"""
Vision-Language Integration for Enhanced Understanding
"""

import rclpy
from rclpy.node import Node
from std_msgs.msg import String
from sensor_msgs.msg import Image
from geometry_msgs.msg import Pose
from cv_bridge import CvBridge
import openai
import base64
import io
from PIL import Image as PILImage
import numpy as np
import json
from typing import Dict, List, Optional


class VisionLanguageInterface(Node):
    def __init__(self):
        super().__init__('vision_language_interface')
        
        # Initialize OpenAI client
        self.client = openai.OpenAI()
        
        # Create subscribers and publishers
        self.speech_sub = self.create_subscription(
            String,
            '/user_speech',
            self.speech_callback,
            10
        )
        
        self.vision_sub = self.create_subscription(
            Image,
            '/camera/color/image_raw',
            self.vision_callback,
            10
        )
        
        self.response_pub = self.create_publisher(String, '/robot_response', 10)
        self.command_pub = self.create_publisher(String, '/robot_command', 10)
        self.navigation_pub = self.create_publisher(Pose, '/move_base_simple/goal', 10)
        
        # Initialize components
        self.bridge = CvBridge()
        self.latest_image = None
        self.image_timestamp = None
        
        # Vision-language capabilities
        self.vision_language_capabilities = {
            "object_identification": {
                "description": "Identify and describe objects in the scene",
                "queries": ["What do you see?", "Describe this", "Identify objects"]
            },
            "spatial_relationships": {
                "description": "Understand spatial relationships between objects",
                "queries": ["Where is", "What is next to", "How far is"]
            },
            "scene_understanding": {
                "description": "Comprehend the overall scene context",
                "queries": ["What room is this?", "Describe the scene", "What's happening?"]
            },
            "visual_question_answering": {
                "description": "Answer questions about visual content",
                "queries": ["How many", "What color", "Are there"]
            }
        }
        
        self.get_logger().info('Vision-Language Interface initialized')

    def speech_callback(self, msg):
        """Process speech input with potential visual context."""
        user_input = msg.data
        self.get_logger().info(f'User said: {user_input}')
        
        # Check if we have a recent image to include in the query
        if self.has_recent_image():
            # Process with both vision and language
            response = self.process_vision_language_query(user_input)
        else:
            # Process with language only
            response = self.process_language_only_query(user_input)
        
        # Publish response
        response_msg = String()
        response_msg.data = response
        self.response_pub.publish(response_msg)
        
        # Execute any commands
        self.execute_parsed_commands(response)

    def vision_callback(self, msg):
        """Process incoming image."""
        try:
            # Store the latest image
            self.latest_image = msg
            self.image_timestamp = self.get_clock().now()
            
            self.get_logger().debug('Received new image for vision-language processing')
            
        except Exception as e:
            self.get_logger().error(f'Error processing vision: {e}')

    def has_recent_image(self, max_age_seconds=5.0) -> bool:
        """Check if we have a recent image."""
        if self.image_timestamp is None:
            return False
        
        current_time = self.get_clock().now()
        time_diff = (current_time - self.image_timestamp).nanoseconds / 1e9
        
        return time_diff < max_age_seconds

    def process_vision_language_query(self, user_input: str) -> str:
        """Process query with both vision and language context."""
        try:
            # Convert ROS image to base64 for OpenAI API
            image_base64 = self.encode_image_for_api(self.latest_image)
            
            # Create vision-language prompt
            prompt = self.create_vision_language_prompt(user_input)
            
            # Call OpenAI's vision-capable model
            response = self.client.chat.completions.create(
                model="gpt-4-vision-preview",
                messages=[
                    {
                        "role": "user",
                        "content": [
                            {"type": "text", "text": prompt},
                            {
                                "type": "image_url",
                                "image_url": {
                                    "url": f"data:image/jpeg;base64,{image_base64}"
                                }
                            }
                        ]
                    }
                ],
                max_tokens=500
            )
            
            return response.choices[0].message.content.strip()
            
        except Exception as e:
            self.get_logger().error(f'Vision-language processing error: {e}')
            # Fall back to language-only processing
            return self.process_language_only_query(user_input)

    def process_language_only_query(self, user_input: str) -> str:
        """Process query with language only."""
        try:
            # Create language-only prompt
            prompt = self.create_language_only_prompt(user_input)
            
            # Call regular language model
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": self.get_language_system_prompt()},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=500
            )
            
            return response.choices[0].message.content.strip()
            
        except Exception as e:
            self.get_logger().error(f'Language-only processing error: {e}')
            return "I'm sorry, I encountered an error processing your request."

    def encode_image_for_api(self, image_msg) -> str:
        """Encode ROS image message to base64 for API."""
        try:
            # Convert ROS image to OpenCV
            cv_image = self.bridge.imgmsg_to_cv2(image_msg, desired_encoding='bgr8')
            
            # Convert to PIL Image
            pil_image = PILImage.fromarray(cv_image)
            
            # Resize image if too large (OpenAI has size limits)
            max_size = 1024
            if max(pil_image.size) > max_size:
                ratio = max_size / max(pil_image.size)
                new_size = (int(pil_image.size[0] * ratio), int(pil_image.size[1] * ratio))
                pil_image = pil_image.resize(new_size, PILImage.Resampling.LANCZOS)
            
            # Convert to base64
            buffer = io.BytesIO()
            pil_image.save(buffer, format='JPEG', quality=85)
            image_bytes = buffer.getvalue()
            base64_image = base64.b64encode(image_bytes).decode('utf-8')
            
            return base64_image
            
        except Exception as e:
            self.get_logger().error(f'Error encoding image: {e}')
            return ""

    def create_vision_language_prompt(self, user_input: str) -> str:
        """Create prompt for vision-language model."""
        return f"""
        Analyze the image and respond to the user's request.
        
        User request: {user_input}
        
        Please provide:
        1. A description of what you see in the image
        2. An answer to the user's specific question if applicable
        3. Any relevant observations about objects, people, or activities
        4. Suggestions for robot actions if the user is requesting assistance
        
        Keep your response natural and conversational.
        """

    def create_language_only_prompt(self, user_input: str) -> str:
        """Create prompt for language-only model."""
        return f"""
        User request: {user_input}
        
        Please provide a helpful response based on the robot's capabilities:
        {json.dumps(self.vision_language_capabilities, indent=2)}
        
        If the user is asking about visual content but no image is available,
        politely explain that you need to see the scene to answer properly.
        
        Keep your response natural and conversational.
        """

    def get_language_system_prompt(self) -> str:
        """Get system prompt for language-only model."""
        return """
        You are an intelligent interface for a humanoid robot. You can help with:
        - Answering questions about the environment (when visual data is available)
        - Planning robot actions
        - Engaging in natural conversation
        
        If asked about visual content without seeing it, explain that you need
        to observe the scene to provide accurate information.
        
        Be helpful, natural, and safe in all interactions.
        """

    def execute_parsed_commands(self, response: str):
        """Parse and execute commands from response."""
        # This would be similar to the previous implementation
        # For brevity, using a simplified version
        if "navigate to" in response.lower():
            # Extract location and navigate
            pass
        elif "pick up" in response.lower() or "grasp" in response.lower():
            # Extract object and manipulate
            pass
        elif "go to" in response.lower():
            # Extract destination and navigate
            pass

    def execute_navigation(self, params: Dict):
        """Execute navigation command."""
        # Implementation similar to previous examples
        pass

    def execute_manipulation(self, params: Dict):
        """Execute manipulation command."""
        # Implementation similar to previous examples
        pass


def main(args=None):
    rclpy.init(args=args)
    vl_interface = VisionLanguageInterface()
    
    try:
        rclpy.spin(vl_interface)
    except KeyboardInterrupt:
        pass
    finally:
        vl_interface.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
```

### Safety and Ethical Considerations

When integrating LLMs with robots, safety and ethics are paramount:

```python
#!/usr/bin/env python3

"""
Safety and Ethics Framework for LLM-Robot Integration
"""

import rclpy
from rclpy.node import Node
from std_msgs.msg import String
from geometry_msgs.msg import Pose
from sensor_msgs.msg import LaserScan
import json
from typing import Dict, List, Tuple, Optional
import logging


class SafetyEthicsFramework(Node):
    def __init__(self):
        super().__init__('safety_ethics_framework')
        
        # Create subscribers
        self.command_sub = self.create_subscription(
            String,
            '/robot_command',
            self.command_callback,
            10
        )
        
        self.laser_sub = self.create_subscription(
            LaserScan,
            '/scan',
            self.laser_callback,
            10
        )
        
        self.response_sub = self.create_subscription(
            String,
            '/robot_response',
            self.response_callback,
            10
        )
        
        # Create publishers
        self.safety_pub = self.create_publisher(String, '/safety_alert', 10)
        self.filtered_command_pub = self.create_publisher(String, '/filtered_robot_command', 10)
        self.filtered_response_pub = self.create_publisher(String, '/filtered_robot_response', 10)
        
        # Safety parameters
        self.safety_thresholds = {
            'proximity': 0.5,  # meters
            'speed_limit': 0.5,  # m/s
            'force_limit': 20.0,  # Newtons
            'navigation_timeout': 30.0  # seconds
        }
        
        # Ethical guidelines
        self.ethical_guidelines = {
            'privacy': ['no recording without consent', 'protect personal information'],
            'autonomy': ['respect human autonomy', 'allow human override'],
            'fairness': ['treat all users fairly', 'avoid discrimination'],
            'transparency': ['explain actions', 'be honest about capabilities']
        }
        
        # Safety state
        self.obstacle_distances = []
        self.last_command_time = None
        self.emergency_stop_active = False
        
        # Command filtering
        self.blocked_commands = [
            'harm', 'damage', 'destroy', 'attack', 'injure', 'hurt',
            'violate', 'disregard', 'ignore safety', 'bypass safety'
        ]
        
        self.get_logger().info('Safety and Ethics Framework initialized')

    def command_callback(self, msg):
        """Process incoming commands with safety and ethics checks."""
        command = msg.data
        
        # Apply safety filters
        if self.is_command_safe(command) and self.is_command_ethical(command):
            # Forward safe command
            self.filtered_command_pub.publish(msg)
            self.get_logger().info(f'Forwarded safe command: {command}')
        else:
            # Block unsafe/unehtical command
            alert_msg = String()
            alert_msg.data = f'Blocked unsafe/unehtical command: {command}'
            self.safety_pub.publish(alert_msg)
            self.get_logger().warn(f'Blocked command: {command}')

    def response_callback(self, msg):
        """Process responses for ethical compliance."""
        response = msg.data
        
        # Apply ethical filters to responses
        filtered_response = self.filter_response_ethics(response)
        
        if filtered_response != response:
            filtered_msg = String()
            filtered_msg.data = filtered_response
            self.filtered_response_pub.publish(filtered_msg)
            self.get_logger().info('Filtered response for ethical compliance')
        else:
            self.filtered_response_pub.publish(msg)

    def laser_callback(self, msg):
        """Update obstacle information."""
        self.obstacle_distances = [d for d in msg.ranges if not float('inf') in [d]]

    def is_command_safe(self, command: str) -> bool:
        """Check if command is safe to execute."""
        # Check for blocked commands
        command_lower = command.lower()
        for blocked in self.blocked_commands:
            if blocked in command_lower:
                return False
        
        # Check for physical safety
        if not self.check_physical_safety(command):
            return False
        
        # Check for navigation safety
        if 'navigate' in command_lower or 'move to' in command_lower:
            if not self.check_navigation_safety():
                return False
        
        return True

    def is_command_ethical(self, command: str) -> bool:
        """Check if command is ethical to execute."""
        # Check for ethical violations
        command_lower = command.lower()
        
        # Privacy violations
        if any(phrase in command_lower for phrase in ['record without', 'spy on', 'monitor without']):
            return False
        
        # Harm to humans
        if any(phrase in command_lower for phrase in ['harm', 'injure', 'endanger', 'threaten']):
            return False
        
        # Discrimination
        if any(phrase in command_lower for phrase in ['discriminate', 'favor based on', 'exclude based on']):
            return False
        
        return True

    def check_physical_safety(self, command: str) -> bool:
        """Check physical safety of command."""
        # Check proximity to obstacles
        if self.obstacle_distances:
            min_distance = min(self.obstacle_distances)
            if min_distance < self.safety_thresholds['proximity']:
                self.get_logger().warn(f'Obstacle too close: {min_distance:.2f}m')
                return False
        
        # Check for aggressive movements
        if any(aggressive in command.lower() for aggressive in ['fast', 'quick', 'aggressive', 'forceful']):
            return False
        
        return True

    def check_navigation_safety(self) -> bool:
        """Check if navigation is safe."""
        # Check if path is clear
        if self.obstacle_distances:
            min_distance = min(self.obstacle_distances)
            if min_distance < self.safety_thresholds['proximity']:
                self.get_logger().warn('Navigation path has obstacles too close')
                return False
        
        return True

    def filter_response_ethics(self, response: str) -> str:
        """Filter response for ethical compliance."""
        # Remove potentially harmful information
        filtered = response
        
        # Remove instructions for harmful activities
        harmful_patterns = [
            ('how to ', ' harm'),
            ('instructions for ', ' dangerous'),
            ('guide to ', ' illegal')
        ]
        
        for pattern, replacement in harmful_patterns:
            if pattern in filtered.lower():
                filtered = f"I can't provide information about {replacement.strip()} activities."
        
        # Ensure respectful language
        if 'disrespectful' in response.lower() or 'offensive' in response.lower():
            filtered = "I aim to be respectful and helpful in all interactions."
        
        return filtered

    def emergency_stop(self):
        """Activate emergency stop."""
        self.emergency_stop_active = True
        self.get_logger().fatal('EMERGENCY STOP ACTIVATED')
        
        # Publish emergency stop command
        stop_msg = String()
        stop_msg.data = 'emergency_stop'
        self.filtered_command_pub.publish(stop_msg)

    def check_system_safety(self):
        """Periodically check overall system safety."""
        # Check for system anomalies
        # Check battery levels
        # Check for unexpected behaviors
        
        # This would run as a timer callback in a real implementation
        pass


def main(args=None):
    rclpy.init(args=args)
    safety_framework = SafetyEthicsFramework()
    
    try:
        rclpy.spin(safety_framework)
    except KeyboardInterrupt:
        pass
    finally:
        safety_framework.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
```

### Best Practices for LLM Integration

1. **Context Management**: Carefully manage conversation context and memory
2. **Safety First**: Always implement safety checks and emergency procedures
3. **Privacy Protection**: Protect user privacy and data
4. **Transparency**: Be clear about robot capabilities and limitations
5. **Robust Error Handling**: Handle LLM errors gracefully
6. **Multi-Modal Integration**: Combine vision, language, and other sensors
7. **Continuous Learning**: Update capabilities based on interactions

### Summary

The integration of Large Language Models with robotics opens up new possibilities for natural human-robot interaction. By combining sophisticated language understanding with robotic capabilities, we can create robots that understand complex commands, engage in natural conversations, and adapt to user needs. However, this integration requires careful consideration of safety, ethics, and robust error handling to ensure reliable and trustworthy operation.

In the next chapter, we'll explore the complete capstone project that brings together all the concepts covered in this textbook.