/**
 * @file stroke_to_pwm_node.cpp
 * @brief change the value of pedal into pwm to control ros2 node
 * 
 * thos node will subscribe /pedal_stroke, and get pedal value from 0 to 4095,
 * and change them from 0 to 255 (pwm signal) by linear relationship, finally publish to pwm_signal.
 * 
 * @author Lego
 */

#include <rclcpp/rclcpp.hpp>
#include <std_msgs/msg/int32.hpp>
#include <algorithm>
#include <cmath>

/**
 * @class StrokeToPwmNode
 * @brief exchange logic of pedal to PWM
 */
class StrokeToPwmNode : public rclcpp::Node
{
public:
  /**
   * @brief structure, used to initialize publisher and subscriber
   */
  StrokeToPwmNode() : Node("stroke_to_pwm_node")
  {
    // subscribe input value of pedal
    sub_ = this->create_subscription<std_msgs::msg::Int32>(
      "/pedal_stroke",
      rclcpp::SensorDataQoS(),
      std::bind(&StrokeToPwmNode::callback, this, std::placeholders::_1));

    // publish pwm signal
    pub_ = this->create_publisher<std_msgs::msg::Int32>("pwm_signal", 10);

    RCLCPP_INFO(this->get_logger(), "stroke_to_pwm_node is running.");
  }

private:
  /**
   * @brief while receiving pedal value, change them to pwm signal and publish
   * 
   * @param msg incoming throttle travel message (0~4095)
   */
  void callback(const std_msgs::msg::Int32::SharedPtr msg)
  {
    int pedal = std::clamp(msg->data, 0, 4095); // avoid input error
    int pwm = std::clamp(static_cast<int>(std::lround(pedal * 255.0 / 4095.0)), 0, 255);

    std_msgs::msg::Int32 out_msg;
    out_msg.data = pwm;
    pub_->publish(out_msg);

    RCLCPP_INFO(this->get_logger(), "pedal: %d -> pwm: %d", pedal, pwm);
  }

  rclcpp::Subscription<std_msgs::msg::Int32>::SharedPtr sub_;
  rclcpp::Publisher<std_msgs::msg::Int32>::SharedPtr pub_;
};

/**
 * @brief start node
 * 
 * @return return int 
 */
int main(int argc, char **argv)
{
  rclcpp::init(argc, argv);
  rclcpp::spin(std::make_shared<StrokeToPwmNode>());
  rclcpp::shutdown();
  return 0;
}

