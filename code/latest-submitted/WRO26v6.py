# Team Downforce — user-provided December 2026 V6 development revision
# Transcribed from team paste; formatting normalized; NOT validated on robot.
# Caveats: 29-degree correction here vs 30-degree reported calibration optimum;
# no auto open/obstacle selection; button A registered twice;
# on_button_a returns before band(); initial state_1 missing from band();
# some gyro loops lack timeout, no parking, spd=40 for wall-following.
import math
import time
import cyberpi
import event
import mbot2
import mbuild

LEFT_SENSOR = 1
FRONT_SENSOR = 2
RIGHT_SENSOR = 3
DETECTION_DISTANCE = 120
FRONT_STOP_DISTANCE = 50

spd = 40
oppsensor = 0
mainsensor = 0
dir = -1
sublevel = 0

k = 1
p = 2
str_ang = 90
ang_range = 40

cam = 1
cam_side = 'right'

TILT = math.radians(29)
ref = 0
straight_ang = 0

def reset_heading():
    global ref
    ref = cyberpi.get_yaw()

def corr_yaw():
    diff = cyberpi.get_yaw() - ref
    if diff > 180:
        diff -= 360
    elif diff < -180:
        diff += 360
    return diff / math.cos(TILT)

def manuever():
    global ref
    ref = straight_ang  # first turn is measured from the start of the straight
    mbot2.servo_set(str_ang + 30 * dir, "all")
    mbot2.forward(50)
    while (corr_yaw() > -90 and dir == 1) or (corr_yaw() < 90 and dir == -1):
        time.sleep(0.01)
    mbot2.EM_stop("ALL")
    mbot2.servo_set(str_ang, "all")
    mbot2.straight(4)

    reset_heading()
    mbot2.servo_set(str_ang - 30 * dir, "all")
    mbot2.forward(50)
    while (corr_yaw() > -90 and dir == -1) or (corr_yaw() < 90 and dir == 1):
        time.sleep(0.01)
    mbot2.EM_stop("ALL")
    mbot2.servo_set(str_ang, "all")
    time.sleep(0.15)
    reset_heading()
    mbot2.servo_set(str_ang - 30 * dir, "all")
    mbot2.forward(50)
    while (corr_yaw() > -90 and dir == -1) or (corr_yaw() < 90 and dir == 1):
        time.sleep(0.01)
    mbot2.EM_stop("ALL")
    mbot2.servo_set(str_ang, "all")
    mbot2.straight(15.67)

    reset_heading()
    mbot2.servo_set(str_ang + 30 * dir, "all")
    mbot2.forward(50)
    while (corr_yaw() > -90 and dir == 1) or (corr_yaw() < 90 and dir == -1):
        time.sleep(0.01)
    mbot2.EM_stop("ALL")
    mbot2.servo_set(str_ang, "all")

def state_1():
    global oppsensor, mainsensor, dir
    mbot2.servo_set(str_ang, "all")
    mbot2.forward(30)
    cyberpi.led.off("all")
    while not (
        mbuild.ultrasonic2.get(LEFT_SENSOR) > DETECTION_DISTANCE
        or mbuild.ultrasonic2.get(RIGHT_SENSOR) > DETECTION_DISTANCE
    ):
        time.sleep(0.01)
    if mbuild.ultrasonic2.get(LEFT_SENSOR) > DETECTION_DISTANCE:
        oppsensor = RIGHT_SENSOR
        mainsensor = LEFT_SENSOR
        dir = -1
        cyberpi.led.show("red red black black black")
    else:
        oppsensor = LEFT_SENSOR
        mainsensor = RIGHT_SENSOR
        dir = 1
        cyberpi.led.show("black black black red red")
    mbot2.EM_stop("ALL")
    time.sleep(1)
    mbot2.forward(50)
    while mbuild.ultrasonic2.get(FRONT_SENSOR) >= FRONT_STOP_DISTANCE:
        time.sleep(0.01)

def state_2():
    mbot2.servo_set(str_ang + 30 * dir, "all")
    cyberpi.led.on(255, 255, 0, "all")
    mbot2.forward(50, 1.8)
    mbot2.servo_set(str_ang, "all")
    mbot2.forward(spd)

def state_2_alt():
    mbot2.servo_set(str_ang + 30 * dir, "all")
    reset_heading()
    cyberpi.led.on(255, 255, 0, "all")
    mbot2.forward(15)
    while (corr_yaw() > -80 and dir == 1) or (corr_yaw() < 80 and dir == -1):
        time.sleep(0.01)
    mbot2.EM_stop("ALL")
    mbot2.servo_set(str_ang, "all")

def state_3_khula():
    mbot2.forward(spd)
    cyberpi.led.on(0, 255, 0, "all")
    while mbuild.ultrasonic2.get(FRONT_SENSOR) >= FRONT_STOP_DISTANCE:
        distance = mbuild.ultrasonic2.get(oppsensor)
        angle = str_ang
        if distance < 22.5:
            angle += 10 * dir
        elif distance < 25:
            angle += 5 * dir
        elif distance < 27.5:
            pass
        elif distance < 30:
            angle -= 5 * dir
        else:
            angle -= 10 * dir
        mbot2.servo_set(angle, "all")
        time.sleep(0.05)
    mbot2.servo_set(str_ang, "all")

def state_3_band():
    global straight_ang
    straight_ang = cyberpi.get_yaw()
    mbot2.forward(spd)
    cyberpi.led.on(0, 255, 0, "all")
    while mbuild.ultrasonic2.get(FRONT_SENSOR) >= FRONT_STOP_DISTANCE:
        distance = mbuild.ultrasonic2.get(oppsensor)
        angle = str_ang
        if distance < 15:
            angle += 10 * dir
        elif distance < 17.5:
            angle += 5 * dir
        elif distance < 20:
            pass
        elif distance < 22.5:
            angle -= 5 * dir
        else:
            angle -= 10 * dir
        mbot2.servo_set(angle, "all")
        time.sleep(0.05)
        if mbuild.smart_camera.detect_sign_location(2, cam_side, cam) or mbuild.smart_camera.detect_sign_location(2, 'bottom', cam):
            mbot2.EM_stop('ALL')
            mbot2.servo_set(str_ang, "all")
            mbot2.straight(-14)
            manuever()
            mbot2.straight(13)
            mbot2.forward(spd)
    mbot2.servo_set(str_ang, "all")

def sens_init():
    while True:
        cyberpi.display.show_label(mbuild.ultrasonic2.get(LEFT_SENSOR), 24, "mid_right", index=0)
        time.sleep(0.05)
        cyberpi.display.show_label(mbuild.ultrasonic2.get(FRONT_SENSOR), 24, "top_mid", index=1)
        time.sleep(0.05)
        cyberpi.display.show_label(mbuild.ultrasonic2.get(RIGHT_SENSOR), 24, "mid_left", index=2)
        time.sleep(0.05)

@event.start
def on_start():
    mbot2.servo_set(str_ang, "all")
    mbuild.ultrasonic2.set_bri(100, 'all', 1)
    mbuild.ultrasonic2.set_bri(100, 'all', 2)
    mbuild.ultrasonic2.set_bri(100, 'all', 3)

def khula():
    state_1()
    while True:
        state_2_alt()
        if sublevel >= 12:
            cyberpi.led.on(0, 0, 255, "all")
            mbot2.straight(50)
            return 0
        state_3_khula()

def band():
    global cam, cam_side
    if dir == -1:
        cam = 1
        cam_side = 'right'
    else:
        cam = 2
        cam_side = 'left'
    mbuild.smart_camera.set_mode("color", cam)
    while True:
        # IMPORTANT: STARTING SEQUENCE HERE; incomplete in team source
        # state_2_alt()
        if sublevel >= 12:
            cyberpi.led.on(0, 0, 255, "all")
            mbot2.straight(50)
            return 0
        state_3_band()

@event.is_press("a")
def on_button_a():
    if mbuild.ultrasonic2.get(FRONT_SENSOR) >= 15:
        khula()
    else:
        band()

@event.is_press("a")
def line():
    global sublevel
    sublevel = 0
    while sublevel < 12:
        while mbuild.quad_rgb_sensor.get_line_sta('all', 1) != 0:
            cyberpi.display.show_label(corr_yaw(), 16, "center", index=0)
            pass
        while mbuild.quad_rgb_sensor.get_line_sta('all', 1) == 0:
            cyberpi.display.show_label(corr_yaw(), 16, "center", index=0)
            pass
        sublevel += 1
        cyberpi.console.clear()
        cyberpi.console.println(sublevel)
        time.sleep(5)

@event.is_press("b")
def on_button_b():
    global sublevel
    cyberpi.stop_other()
    mbot2.EM_stop("ALL")
    mbot2.servo_set(str_ang, "all")
    reset_heading()
    sublevel = 0
    mbuild.ultrasonic2.set_bri(100, 'all', 1)
    mbuild.ultrasonic2.set_bri(100, 'all', 2)
    mbuild.ultrasonic2.set_bri(100, 'all', 3)

@event.is_press("up")
def on_joystick_up():
    sens_init()

@event.is_press("right")
def on_joystick_right():
    while True:
        cyberpi.display.show_label(cyberpi.get_pitch(), 24, "mid_right", index=0)
        cyberpi.display.show_label(cyberpi.get_roll(), 24, "top_mid", index=1)
        cyberpi.display.show_label(cyberpi.get_yaw(), 24, "mid_left", index=2)
        cyberpi.display.show_label(corr_yaw(), 24, "bottom_mid", index=3)

@event.is_press("left")
def on_joystick_left():
    cyberpi.reset_rotation('all')
    cyberpi.reset_yaw()
    reset_heading()
