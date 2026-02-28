#!/usr/bin/env python
# -*- coding: utf-8 -*-

import rosbag
import matplotlib.pyplot as plt
import numpy as np
import csv
from tf.transformations import euler_from_quaternion

bag_path = "/home/wbb/my_imu3.bag"
csv_path = "/home/wbb/My_data/imu_data_nothing.csv"

bag = rosbag.Bag(bag_path)
times, acc_x, acc_y, acc_z = [], [], [], []
gyro_x, gyro_y, gyro_z = [], [], []
rolls, pitches, yaws = [], [], []

for topic, msg, t in bag.read_messages(topics=['/mavros/imu/data']):
    time_sec = t.to_sec()
    times.append(time_sec)

    acc_x.append(msg.linear_acceleration.x)
    acc_y.append(msg.linear_acceleration.y)
    acc_z.append(msg.linear_acceleration.z)

    gyro_x.append(msg.angular_velocity.x)
    gyro_y.append(msg.angular_velocity.y)
    gyro_z.append(msg.angular_velocity.z)

    q = msg.orientation
    (roll, pitch, yaw) = euler_from_quaternion([q.x, q.y, q.z, q.w])
    rolls.append(roll)
    pitches.append(pitch)
    yaws.append(yaw)

bag.close()

# Save CSV
with open(csv_path, 'w') as f:
    writer = csv.writer(f)
    writer.writerow(['Time', 'AccX', 'AccY', 'AccZ', 'GyroX', 'GyroY', 'GyroZ', 'Roll', 'Pitch', 'Yaw'])
    for i in range(len(times)):
        writer.writerow([times[i], acc_x[i], acc_y[i], acc_z[i],
                         gyro_x[i], gyro_y[i], gyro_z[i],
                         rolls[i], pitches[i], yaws[i]])

# Plot
plt.figure(figsize=(12, 8))

plt.subplot(3, 1, 1)
plt.plot(times, acc_x, label='AccX')
plt.plot(times, acc_y, label='AccY')
plt.plot(times, acc_z, label='AccZ')
plt.ylabel('Acceleration (m/s^2)')
plt.legend()

plt.subplot(3, 1, 2)
plt.plot(times, gyro_x, label='GyroX')
plt.plot(times, gyro_y, label='GyroY')
plt.plot(times, gyro_z, label='GyroZ')
plt.ylabel('Angular Velocity (rad/s)')
plt.legend()

plt.subplot(3, 1, 3)
plt.plot(times, rolls, label='Roll')
plt.plot(times, pitches, label='Pitch')
plt.plot(times, yaws, label='Yaw')
plt.xlabel('Time (s)')
plt.ylabel('Orientation (rad)')
plt.legend()

plt.tight_layout()
plt.savefig("/home/wbb/My_data/imu_plot.png")
plt.show()

