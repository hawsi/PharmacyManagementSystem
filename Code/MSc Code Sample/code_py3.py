from flask import Flask, render_template, request, redirect, Response
import mysql.connector
import cv2
import mediapipe as mp
import math
import time

app = Flask(__name__)

#global count
#count = 0

frmecont =10

global framecount
global video_dic
video_dic = {}
global avg_angle
avg_angle = 0
global dict_angle
dict_angle = {}
global webcam_dic
webcam_dic = {}
global dic_v_10
global dic_ang_diff
dic_ang_diff = {}
global dic_partial_ang_diff
dic_partial_ang_diff = {}
global lframecount
lframecount = 0

conn=mysql.connector.connect(host="remotemysql.com" ,user="L3CYSzloq4" ,password="GyCQg6EV7Z" ,database="L3CYSzloq4")
cursor=conn.cursor()

# Extract frames from video or webcam (Sample code)
##uploaded_video = cv2.VideoCapture('poseVideos/6.webm')
##camera = cv2.VideoCapture('poseVideos/6.webm')
#uploaded_video = cv2.VideoCapture('poseVideos/6.webm')
#camera = cv2.VideoCapture(0)


@app.route('/')
def index():
    return render_template('login.html')


@app.route('/home')
def home_page():
    return render_template('index.html')


@app.route('/login')
def login_page():
    return render_template('login.html')


@app.route('/login_validation',methods=['POST'])
def login_validation():
    suname=request.form.get('uuname')
    spassword=request.form.get('upassword')

    cursor.execute("""SELECT * FROM users WHERE uname LIKE '{}' AND password LIKE {}""".format(suname,spassword))
    print(cursor)
    users=cursor.fetchall()
    #users=[]
    if len(users)>0:
        #return redirect('/home')
        return render_template('index.html')
    else:
        return render_template('login.html')

@app.route('/register')
def registration_page():
    return render_template('register.html')

@app.route('/add_user',methods=['POST'])
def add_user():
    puid = request.form.get('uuid')
    puname=request.form.get('uuname')
    pemail=request.form.get('uemail')
    pphone_no=request.form.get('uphone_no')
    ppassword=request.form.get('upassword')

    cursor.execute("""INSERT INTO users (user_id,uname,email,phone_no,password) VALUES ({},'{}','{}',{},{})""".format(puid, puname, pemail, pphone_no, ppassword))
    conn.commit()
    global  msg
    msg = 'User registered successfully'
    return render_template('login.html', msg=msg)

@app.route('/results')
def results_page():
    global dic_ang_diff
    return render_template('results.html', dict_angle = dic_ang_diff)

@app.route('/partByResults')
def partial_results_page():
    global dic_partial_ang_diff
    return render_template('sample.html', dict_angle_partial = dic_partial_ang_diff)

def gen_frames_video():
    #uploaded_video = cv2.VideoCapture('poseVideos/6.webm')
    uploaded_video = cv2.VideoCapture('poseVideos/h.webm')
    #Create object model that we can detect the image
    mpPose = mp.solutions.pose
    pose = mpPose.Pose()
    mpDraw = mp.solutions.drawing_utils
    pTime = 0
    global lframecount
    global framecount
    framecount = 0
    global video_dic
    global dic_v_10

## Select random frames and extract the landmark (x coordinate, y coordinate, id) of the thirty-two key points (sample code)

    while True:
#        count += 1
        try:
            # print("framecount 1: ", framecount)
            framecount += 1
            # print("framecount 2: ", framecount)
            success, frame = uploaded_video.read()  # read the camera frame
            if framecount % frmecont != 0:
                continue
            #print("framecount of video sssss: ", framecount)
            #print("framecount of video ssssss: ", framecount / 20)

            #        imgRGB = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            # send the img to our model
            results = pose.process(frame)
            # results = pose.process(frame)
            # print(results.pose_landmarks)
            lmList = []

        except Exception as e:
            print("except1" , e)

        try:

            if results.pose_landmarks:
                mpDraw.draw_landmarks(frame, results.pose_landmarks, mpPose.POSE_CONNECTIONS)

                for id, lm in enumerate(results.pose_landmarks.landmark):
                    h, w, c = frame.shape
                    # print(id, lm)
                    # get the actual pixel value of landmarks
                    cx, cy = int(lm.x * w), int(lm.y * h)
                    lmList.append([id, cx, cy])
                    cv2.circle(frame, (cx, cy), 5, (255, 0, 0), cv2.FILLED)

        except Exception as e1:
            print("except 2" , e1)

        cTime = time.time()
        fps = 1 / (cTime - pTime)
        pTime = cTime

        cv2.putText(frame, str(int(fps)), (70, 50), cv2.FONT_HERSHEY_PLAIN, 3, (255, 0, 0), 3)
        cv2.waitKey(1)

        if not success:
            break
        else:
            ret, buffer = cv2.imencode('.jpg', frame)
            frame = buffer.tobytes()
            yield (b'--frame\r\n'b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')  # concat frame one by one and show result

       # print("video_lmlist")
       # print(lmList)
        # angle_12_v -  14, 12, 24
        # angle_11_v -  13, 11, 23

        # angle_13_v -  11, 13, 15
        # angle_14_v -  12, 14, 16

        # angle_23_v - 11, 23, 25
        # angle_24_v - 12, 24, 26

        # angle_25_v - 23, 25, 27
        # angle_26_v - 24, 26, 28

        try:
            if framecount % frmecont == 0:
                lframecount = framecount
                # angle_13_v -  11, 13, 15
                val1_11_v = lmList[11].pop(1)
                #print('val1_11_v', val1_11_v)
                val1_13_v = lmList[13].pop(1)
                #print('val1_13_v', val1_13_v)
                val2_11_v = lmList[11].pop(-1)
                #print('val2_11_v', val2_11_v)
                val2_13_v = lmList[13].pop(-1)
                #print('val2_13_v', val2_13_v)
                val1_15_v = lmList[15].pop(1)
                #print('val1_15_v', val1_15_v)
                val2_15_v = lmList[15].pop(-1)
                #print('val2_15_v', val2_15_v)

                # angle_14_v -  12, 14, 16
                val1_12_v = lmList[12].pop(1)
                #print('val1_12_v', val1_12_v)
                val1_14_v = lmList[14].pop(1)
                #print('val1_14_v', val1_14_v)
                val2_12_v = lmList[12].pop(-1)
                #print('val2_12_v', val2_12_v)
                val2_14_v = lmList[14].pop(-1)
                #print('val2_14_v', val2_14_v)
                val1_16_v = lmList[16].pop(1)
                #print('val1_16_v', val1_16_v)
                val2_16_v = lmList[16].pop(-1)
                #print('val2_16_v', val2_16_v)

                # angle_23_v - 11, 23, 25
                # b_val1_11_v = lmList[11].pop(1)
                b_val1_11_v = val1_11_v
                #print('b_val1_11_v', b_val1_11_v)
                b_val1_23_v = lmList[23].pop(1)
                #print('b_val1_23_v', b_val1_23_v)
                # b_val2_11_v = lmList[11].pop(-1)
                b_val2_11_v = val2_11_v
                #print('b_val2_11_v', b_val2_11_v)
                b_val2_23_v = lmList[23].pop(-1)
                #print('b_val2_23_v', b_val2_23_v)
                b_val1_25_v = lmList[25].pop(1)
                #print('b_val1_25_v', b_val1_25_v)
                b_val2_25_v = lmList[25].pop(-1)
                #print('b_val2_25_v', b_val2_25_v)

                # angle_24_v - 12, 24, 26
                # b_val1_12_v = lmList[12].pop(1)
                b_val1_12_v = val1_12_v
                #print('b_val1_12_v', b_val1_12_v)
                b_val1_24_v = lmList[24].pop(1)
                #print('b_val1_24_v', b_val1_24_v)
                # b_val2_12_v = lmList[12].pop(-1)
                b_val2_12_v = val2_12_v
                #print('b_val2_12_v', b_val2_12_v)
                b_val2_24_v = lmList[24].pop(-1)
                #print('b_val2_24_v', b_val2_24_v)
                b_val1_26_v = lmList[26].pop(1)
                #print('b_val1_26_v', b_val1_26_v)
                b_val2_26_v = lmList[26].pop(-1)
                #print('b_val2_26_v', b_val2_26_v)

                # angle_25_v - 23, 25, 27
                # l_val1_23_v = lmList[23].pop(1)
                l_val1_23_v = b_val1_23_v
                #print('l_val1_23_v', l_val1_23_v)
                # l_val1_25_v = lmList[25].pop(1)
                l_val1_25_v = b_val1_25_v
                #print('l_val1_25_v', l_val1_25_v)
                # l_val2_23_v = lmList[23].pop(-1)
                l_val2_23_v = b_val2_23_v
                #print('l_val2_23_v', l_val2_23_v)
                # l_val2_25_v = lmList[25].pop(-1)
                l_val2_25_v = b_val2_25_v
                #print('l_val2_25_v', l_val2_25_v)
                l_val1_27_v = lmList[27].pop(1)
                #print('l_val1_27_v', l_val1_27_v)
                l_val2_27_v = lmList[27].pop(-1)
                #print('l_val2_27_v', l_val2_27_v)

                # angle_26_v - 24, 26, 28
                l_val1_24_v = b_val1_24_v
                #print('l_val1_24_v', l_val1_24_v)
                l_val1_26_v = b_val1_26_v
                #print('l_val1_26_v', l_val1_26_v)
                l_val2_24_v = b_val2_24_v
                #print('l_val2_24_v', l_val2_24_v)
                l_val2_26_v = b_val2_26_v
                #print('l_val2_26_v', l_val2_26_v)
                l_val1_28_v = lmList[28].pop(1)
                #print('l_val1_28_v', l_val1_28_v)
                l_val2_28_v = lmList[28].pop(-1)
                #print('l_val2_28_v', l_val2_28_v)

                # angle_12_v -  14, 12, 24
                s_val1_14_v = val1_14_v
                #print('s_val1_14_v', s_val1_14_v)
                s_val1_12_v = val1_12_v
                #print('s_val1_12_v', s_val1_12_v)
                s_val2_14_v = val2_14_v
                #print('s_val2_14_v', s_val2_14_v)
                s_val2_12_v = val2_12_v
                #print('s_val2_12_v', s_val2_12_v)
                s_val1_24_v = b_val1_24_v
                #print('s_val1_24_v', s_val1_24_v)
                s_val2_24_v = b_val2_24_v
                #print('s_val2_24_v', s_val2_24_v)

                # angle_11_v -  13, 11, 23
                s_val1_13_v = val1_13_v
                #print('s_val1_13_v', s_val1_13_v)
                s_val1_11_v = val1_11_v
                #print('s_val1_11_v', s_val1_11_v)
                s_val2_13_v = val2_13_v
                #print('s_val2_13_v', s_val2_13_v)
                s_val2_11_v = val2_11_v
                #print('s_val2_11_v', s_val2_11_v)
                s_val1_23_v = b_val1_23_v
                #print('s_val1_23_v', s_val1_23_v)
                s_val2_23_v = b_val2_23_v
                #print('s_val2_23_v', s_val2_23_v)

                # -------------------------------------------------------------------------------------------------#

                # angle_13_v -  11, 13, 15
                l_11_13_v = math.sqrt(math.pow((val1_11_v - val1_13_v), 2) + math.pow((val2_11_v - val2_13_v), 2))
                l_13_15_v = math.sqrt(math.pow((val1_13_v - val1_15_v), 2) + math.pow((val2_13_v - val2_15_v), 2))
                l_11_15_v = math.sqrt(math.pow((val1_11_v - val1_15_v), 2) + math.pow((val2_11_v - val2_15_v), 2))

                # angle_14_v -  12, 14, 16
                l_12_14_v = math.sqrt(math.pow((val1_12_v - val1_14_v), 2) + math.pow((val2_12_v - val2_14_v), 2))
                l_14_16_v = math.sqrt(math.pow((val1_14_v - val1_16_v), 2) + math.pow((val2_14_v - val2_16_v), 2))
                l_12_16_v = math.sqrt(math.pow((val1_12_v - val1_16_v), 2) + math.pow((val2_12_v - val2_16_v), 2))

                # angle_23_v - 11, 23, 25
                b_l_11_23_v = math.sqrt(math.pow((b_val1_11_v - b_val1_23_v), 2) + math.pow((b_val2_11_v - b_val2_23_v), 2))
                b_l_23_25_v = math.sqrt(math.pow((b_val1_23_v - b_val1_25_v), 2) + math.pow((b_val2_23_v - b_val2_25_v), 2))
                b_l_11_25_v = math.sqrt(math.pow((b_val1_11_v - b_val1_25_v), 2) + math.pow((b_val2_11_v - b_val2_25_v), 2))

                # angle_24_v - 12, 24, 26
                b_l_12_24_v = math.sqrt(math.pow((b_val1_12_v - b_val1_24_v), 2) + math.pow((b_val2_12_v - b_val2_24_v), 2))
                b_l_24_26_v = math.sqrt(math.pow((b_val1_24_v - b_val1_26_v), 2) + math.pow((b_val2_24_v - b_val2_26_v), 2))
                b_l_12_26_v = math.sqrt(math.pow((b_val1_12_v - b_val1_26_v), 2) + math.pow((b_val2_12_v - b_val2_26_v), 2))

                # angle_25_v - 23, 25, 27
                l_l_23_25_v = math.sqrt(math.pow((l_val1_23_v - l_val1_25_v), 2) + math.pow((l_val2_23_v - l_val2_25_v), 2))
                l_l_25_27_v = math.sqrt(math.pow((l_val1_25_v - l_val1_27_v), 2) + math.pow((l_val2_25_v - l_val2_27_v), 2))
                l_l_23_27_v = math.sqrt(math.pow((l_val1_23_v - l_val1_27_v), 2) + math.pow((l_val2_23_v - l_val2_27_v), 2))

                # angle_26_v - 24, 26, 28
                l_l_24_26_v = math.sqrt(math.pow((l_val1_24_v - l_val1_26_v), 2) + math.pow((l_val2_24_v - l_val2_26_v), 2))
                l_l_26_28_v = math.sqrt(math.pow((l_val1_26_v - l_val1_28_v), 2) + math.pow((l_val2_26_v - l_val2_28_v), 2))
                l_l_24_28_v = math.sqrt(math.pow((l_val1_24_v - l_val1_28_v), 2) + math.pow((l_val2_24_v - l_val2_28_v), 2))

                # angle_12_v -  14, 12, 24
                s_l_14_12_v = math.sqrt(math.pow((s_val1_14_v - s_val1_12_v), 2) + math.pow((s_val2_14_v - s_val2_12_v), 2))
                s_l_12_24_v = math.sqrt(math.pow((s_val1_12_v - s_val1_24_v), 2) + math.pow((s_val2_12_v - s_val2_24_v), 2))
                s_l_14_24_v = math.sqrt(math.pow((s_val1_14_v - s_val1_24_v), 2) + math.pow((s_val2_14_v - s_val2_24_v), 2))

                # angle_11_v -  13, 11, 23
                s_l_13_11_v = math.sqrt(math.pow((s_val1_13_v - s_val1_11_v), 2) + math.pow((s_val2_13_v - s_val2_11_v), 2))
                s_l_11_23_v = math.sqrt(math.pow((s_val1_11_v - s_val1_23_v), 2) + math.pow((s_val2_11_v - s_val2_23_v), 2))
                s_l_13_23_v = math.sqrt(math.pow((s_val1_13_v - s_val1_23_v), 2) + math.pow((s_val2_13_v - s_val2_23_v), 2))

                # -------------------------------------------------------------------------------------------------

                # angle_13_v -  11, 13, 15
                angle_13_v_10 = (math.acos((math.pow(l_11_13_v, 2) + math.pow(l_13_15_v, 2) - math.pow(l_11_15_v, 2)) / (
                        2 * l_11_13_v * l_13_15_v)) * 180) / math.pi
                #print('angle_13_v', angle_13_v_10)

                # angle_14_v -  12, 14, 16
                angle_14_v_10 = (math.acos((math.pow(l_12_14_v, 2) + math.pow(l_14_16_v, 2) - math.pow(l_12_16_v, 2)) / (
                        2 * l_12_14_v * l_14_16_v)) * 180) / math.pi
                #print('angle_14_v', angle_14_v_10)

                # angle_23_v - 11, 23, 25
                b_angle_23_v_10 = (math.acos(
                    (math.pow(b_l_11_23_v, 2) + math.pow(b_l_23_25_v, 2) - math.pow(b_l_11_25_v, 2)) / (
                            2 * b_l_11_23_v * b_l_23_25_v)) * 180) / math.pi
                #print('b_angle_23_v', b_angle_23_v_10)

                # angle_24_v - 12, 24, 26
                b_angle_24_v_10 = (math.acos(
                    (math.pow(b_l_12_24_v, 2) + math.pow(b_l_24_26_v, 2) - math.pow(b_l_12_26_v, 2)) / (
                            2 * b_l_12_24_v * b_l_24_26_v)) * 180) / math.pi
                #print('b_angle_24_v', b_angle_24_v_10)

                # angle_25_v - 23, 25, 27
                l_angle_25_v_10 = (math.acos(
                    (math.pow(l_l_23_25_v, 2) + math.pow(l_l_25_27_v, 2) - math.pow(l_l_23_27_v, 2)) / (
                            2 * l_l_23_25_v * l_l_25_27_v)) * 180) / math.pi
                #print('l_angle_25_v', l_angle_25_v_10)

                # angle_26_v - 24, 26, 28
                l_angle_26_v_10 = (math.acos(
                    (math.pow(l_l_24_26_v, 2) + math.pow(l_l_26_28_v, 2) - math.pow(l_l_24_28_v, 2)) / (
                            2 * l_l_24_26_v * l_l_26_28_v)) * 180) / math.pi
                #print('l_angle_26_v', l_angle_26_v_10)

                # angle_12_v -  14, 12, 24
                s_angle_12_v_10 = (math.acos(
                    (math.pow(s_l_14_12_v, 2) + math.pow(s_l_12_24_v, 2) - math.pow(s_l_14_24_v, 2)) / (
                            2 * s_l_14_12_v * s_l_12_24_v)) * 180) / math.pi
                #print('s_angle_12_v', s_angle_12_v_10)

                # angle_11_v -  13, 11, 23
                s_angle_11_v_10 = (math.acos(
                    (math.pow(s_l_13_11_v, 2) + math.pow(s_l_11_23_v, 2) - math.pow(s_l_13_23_v, 2)) / (
                            2 * s_l_13_11_v * s_l_11_23_v)) * 180) / math.pi
                #print('s_angle_11_v', s_angle_11_v_10)

                dic_v_10 = {'angle_13_v': angle_13_v_10, 'angle_14_v': angle_14_v_10, 'b_angle_23_v': b_angle_23_v_10,
                            'b_angle_24_v': b_angle_24_v_10, 'l_angle_25_v': l_angle_25_v_10,
                            'l_angle_26_v': l_angle_26_v_10, 's_angle_12_v': s_angle_12_v_10, 's_angle_11_v': s_angle_11_v_10}
                #print("print_dic_10_baanu_video", dic_v_10)
                #print("print_baanu_framecount_v", framecount, "print_dic_baanu_v", dic_v_10)

                #video_dic = {}
                #video_dic['id'] = framecount
                video_dic[framecount] = dic_v_10

                #print('video_dic : ', video_dic)

        except Exception as e6:
            print("except3 ", e6)
            # -------------------------------------------------------------------------------------------------

def gen_frames_webcam():
    #camera = cv2.VideoCapture('poseVideos/6.webm')
    camera = cv2.VideoCapture('poseVideos/h.webm')
    mpPose_webcam = mp.solutions.pose
    pose_webcam = mpPose_webcam.Pose()
    mpDraw_webcam = mp.solutions.drawing_utils
    pTime_webcam = 0
    global lframecount
    framecount_w = 0
    global video_dic
    global avg_angle
    global dic_ang_diff
    global dic_partial_ang_diff
    global dic_v_10
    global webcam_dic

    while True:
#       print('count bbbb: ', count)
        try:
            framecount_w += 1
            success, frame_webcam = camera.read()  # read the camera frame
            
            
            
            
            if framecount_w % frmecont != 0:
                continue
                
            #print(camera.get(cv2.CAP_PROP_POS_FRAMES))    #get frame count
            
            
            
            
            #print("framecount_webcam: ssss ", framecount_w)
            #print("framecount_webcam: by 20 ", framecount_w / 20)

            # read the camera frame
            #        imgRGB_webcam = cv2.cvtColor(frame_webcam, cv2.COLOR_BGR2RGB)
            # send the img to our model
            results_webcam = pose_webcam.process(frame_webcam)
            # results = pose.process(frame)
            # print(results.pose_landmarks)
            lmList_webcam = []

        except Exception as e3:
            print("except4" , e3)

        try:

            if results_webcam.pose_landmarks:
                mpDraw_webcam.draw_landmarks(frame_webcam, results_webcam.pose_landmarks, mpPose_webcam.POSE_CONNECTIONS)

                for id, lm in enumerate(results_webcam.pose_landmarks.landmark):
                    h, w, c = frame_webcam.shape
                    # print(id, lm)
                    # get the actual pixel value of landmarks
                    cx, cy = int(lm.x * w), int(lm.y * h)
                    lmList_webcam.append([id, cx, cy])
                    cv2.circle(frame_webcam, (cx, cy), 5, (255, 0, 0), cv2.FILLED)

        except Exception as e4:
            print("except5", e4)

        cTime_webcam = time.time()
        fps = 1 / (cTime_webcam - pTime_webcam)
        pTime_webcam = cTime_webcam

        cv2.putText(frame_webcam, str(int(fps)), (70, 50), cv2.FONT_HERSHEY_PLAIN, 3, (255, 0, 0), 3)
        cv2.waitKey(1)

        if not success:
            break
        else:
            ret, buffer = cv2.imencode('.jpg', frame_webcam)
            frame_webcam = buffer.tobytes()
            yield (b'--frame\r\n'
                   b'Content-Type: image/jpeg\r\n\r\n' + frame_webcam + b'\r\n')  # concat frame one by one and show result


        #print("webcam_lmlist")
        #print(lmList_webcam)

        # angle_12_v -  14, 12, 24
        # angle_11_v -  13, 11, 23

        # angle_13_w -  11, 13, 15
        # angle_14_w -  12, 14, 16

        # angle_23_w - 11, 23, 25
        # angle_24_w - 12, 24, 26

        # angle_25_w - 23, 25, 27
        # angle_26_w - 24, 26, 28

        try:

            if framecount_w % frmecont == 0:
                # angle_13_w -  11, 13, 15
                val1_11_w = lmList_webcam[11].pop(1)
                val1_13_w = lmList_webcam[13].pop(1)
                val2_11_w = lmList_webcam[11].pop(-1)
                val2_13_w = lmList_webcam[13].pop(-1)
                val1_15_w = lmList_webcam[15].pop(1)
                val2_15_w = lmList_webcam[15].pop(-1)

                # angle_14_w -  12, 14, 16
                val1_12_w = lmList_webcam[12].pop(1)
                val1_14_w = lmList_webcam[14].pop(1)
                val2_12_w = lmList_webcam[12].pop(-1)
                val2_14_w = lmList_webcam[14].pop(-1)
                val1_16_w = lmList_webcam[16].pop(1)
                val2_16_w = lmList_webcam[16].pop(-1)

                # angle_23_w - 11, 23, 25
                # b_val1_11_w = lmList_webcam[11].pop(1)
                b_val1_11_w = val1_11_w
                b_val1_23_w = lmList_webcam[23].pop(1)
                # b_val2_11_w = lmList_webcam[11].pop(-1)
                b_val2_11_w = val2_11_w
                b_val2_23_w = lmList_webcam[23].pop(-1)
                b_val1_25_w = lmList_webcam[25].pop(1)
                b_val2_25_w = lmList_webcam[25].pop(-1)

                # angle_24_w - 12, 24, 26
                # b_val1_12_w = lmList_webcam[12].pop(1)
                b_val1_12_w = val1_12_w
                b_val1_24_w = lmList_webcam[24].pop(1)
                # b_val2_12_w = lmList_webcam[12].pop(-1)
                b_val2_12_w = val2_12_w
                b_val2_24_w = lmList_webcam[24].pop(-1)
                b_val1_26_w = lmList_webcam[26].pop(1)
                b_val2_26_w = lmList_webcam[26].pop(-1)

                # angle_25_w - 23, 25, 27
                # l_val1_23_w = lmList_webcam[23].pop(1)
                l_val1_23_w = b_val1_23_w
                # l_val1_25_w = lmList_webcam[25].pop(1)
                l_val1_25_w = b_val1_25_w
                # l_val2_23_w = lmList_webcam[23].pop(-1)
                l_val2_23_w = b_val2_23_w
                # l_val2_25_w = lmList_webcam[25].pop(-1)
                l_val2_25_w = b_val2_25_w
                l_val1_27_w = lmList_webcam[27].pop(1)
                l_val2_27_w = lmList_webcam[27].pop(-1)

                # angle_26_w - 24, 26, 28
                l_val1_24_w = b_val1_24_w
                l_val1_26_w = b_val1_26_w
                l_val2_24_w = b_val2_24_w
                l_val2_26_w = b_val2_26_w
                l_val1_28_w = lmList_webcam[28].pop(1)
                l_val2_28_w = lmList_webcam[28].pop(-1)

                # angle_12_v -  14, 12, 24
                s_val1_14_w = val1_14_w
                s_val1_12_w = val1_12_w
                s_val2_14_w = val2_14_w
                s_val2_12_w = val2_12_w
                s_val1_24_w = b_val1_24_w
                s_val2_24_w = b_val2_24_w

                # angle_11_v -  13, 11, 23
                s_val1_13_w = val1_13_w
                s_val1_11_w = val1_11_w
                s_val2_13_w = val2_13_w
                s_val2_11_w = val2_11_w
                s_val1_23_w = b_val1_23_w
                s_val2_23_w = b_val2_23_w

                # -------------------------------------------------------------------------------------------------

                # angle_13_w -  11, 13, 15
                l_11_13_w = math.sqrt(math.pow((val1_11_w - val1_13_w), 2) + math.pow((val2_11_w - val2_13_w), 2))
                l_13_15_w = math.sqrt(math.pow((val1_13_w - val1_15_w), 2) + math.pow((val2_13_w - val2_15_w), 2))
                l_11_15_w = math.sqrt(math.pow((val1_11_w - val1_15_w), 2) + math.pow((val2_11_w - val2_15_w), 2))

                # angle_14_w -  12, 14, 16
                l_12_14_w = math.sqrt(math.pow((val1_12_w - val1_14_w), 2) + math.pow((val2_12_w - val2_14_w), 2))
                l_14_16_w = math.sqrt(math.pow((val1_14_w - val1_16_w), 2) + math.pow((val2_14_w - val2_16_w), 2))
                l_12_16_w = math.sqrt(math.pow((val1_12_w - val1_16_w), 2) + math.pow((val2_12_w - val2_16_w), 2))

                # angle_23_w - 11, 23, 25
                b_l_11_23_w = math.sqrt(math.pow((b_val1_11_w - b_val1_23_w), 2) + math.pow((b_val2_11_w - b_val2_23_w), 2))
                b_l_23_25_w = math.sqrt(math.pow((b_val1_23_w - b_val1_25_w), 2) + math.pow((b_val2_23_w - b_val2_25_w), 2))
                b_l_11_25_w = math.sqrt(math.pow((b_val1_11_w - b_val1_25_w), 2) + math.pow((b_val2_11_w - b_val2_25_w), 2))

                # angle_24_w - 12, 24, 26
                b_l_12_24_w = math.sqrt(math.pow((b_val1_12_w - b_val1_24_w), 2) + math.pow((b_val2_12_w - b_val2_24_w), 2))
                b_l_24_26_w = math.sqrt(math.pow((b_val1_24_w - b_val1_26_w), 2) + math.pow((b_val2_24_w - b_val2_26_w), 2))
                b_l_12_26_w = math.sqrt(math.pow((b_val1_12_w - b_val1_26_w), 2) + math.pow((b_val2_12_w - b_val2_26_w), 2))

                # angle_25_v - 23, 25, 27
                l_l_23_25_w = math.sqrt(math.pow((l_val1_23_w - l_val1_25_w), 2) + math.pow((l_val2_23_w - l_val2_25_w), 2))
                l_l_25_27_w = math.sqrt(math.pow((l_val1_25_w - l_val1_27_w), 2) + math.pow((l_val2_25_w - l_val2_27_w), 2))
                l_l_23_27_w = math.sqrt(math.pow((l_val1_23_w - l_val1_27_w), 2) + math.pow((l_val2_23_w - l_val2_27_w), 2))

                # angle_26_w - 24, 26, 28
                l_l_24_26_w = math.sqrt(math.pow((l_val1_24_w - l_val1_26_w), 2) + math.pow((l_val2_24_w - l_val2_26_w), 2))
                l_l_26_28_w = math.sqrt(math.pow((l_val1_26_w - l_val1_28_w), 2) + math.pow((l_val2_26_w - l_val2_28_w), 2))
                l_l_24_28_w = math.sqrt(math.pow((l_val1_24_w - l_val1_28_w), 2) + math.pow((l_val2_24_w - l_val2_28_w), 2))

                # angle_12_w -  14, 12, 24
                s_l_14_12_w = math.sqrt(math.pow((s_val1_14_w - s_val1_12_w), 2) + math.pow((s_val2_14_w - s_val2_12_w), 2))
                s_l_12_24_w = math.sqrt(math.pow((s_val1_12_w - s_val1_24_w), 2) + math.pow((s_val2_12_w - s_val2_24_w), 2))
                s_l_14_24_w = math.sqrt(math.pow((s_val1_14_w - s_val1_24_w), 2) + math.pow((s_val2_14_w - s_val2_24_w), 2))

                # angle_11_w -  13, 11, 23
                s_l_13_11_w = math.sqrt(math.pow((s_val1_13_w - s_val1_11_w), 2) + math.pow((s_val2_13_w - s_val2_11_w), 2))
                s_l_11_23_w = math.sqrt(math.pow((s_val1_11_w - s_val1_23_w), 2) + math.pow((s_val2_11_w - s_val2_23_w), 2))
                s_l_13_23_w = math.sqrt(math.pow((s_val1_13_w - s_val1_23_w), 2) + math.pow((s_val2_13_w - s_val2_23_w), 2))

                # -------------------------------------------------------------------------------------------------


                # angle_13_w -  11, 13, 15
                angle_13_w_10 = (math.acos((math.pow(l_11_13_w, 2) + math.pow(l_13_15_w, 2) - math.pow(l_11_15_w, 2)) / (
                        2 * l_11_13_w * l_13_15_w)) * 180) / math.pi
                #print('angle_13_w', angle_13_w_10)

                # angle_14_w -  12, 14, 16
                angle_14_w_10 = (math.acos((math.pow(l_12_14_w, 2) + math.pow(l_14_16_w, 2) - math.pow(l_12_16_w, 2)) / (
                        2 * l_12_14_w * l_14_16_w)) * 180) / math.pi
                #print('angle_14_w', angle_14_w_10)

                # angle_23_w - 11, 23, 25
                b_angle_23_w_10 = (math.acos(
                    (math.pow(b_l_11_23_w, 2) + math.pow(b_l_23_25_w, 2) - math.pow(b_l_11_25_w, 2)) / (
                            2 * b_l_11_23_w * b_l_23_25_w)) * 180) / math.pi
                #print('b_angle_23_w', b_angle_23_w_10)

                # angle_24_w - 12, 24, 26
                b_angle_24_w_10 = (math.acos(
                    (math.pow(b_l_12_24_w, 2) + math.pow(b_l_24_26_w, 2) - math.pow(b_l_12_26_w, 2)) / (
                            2 * b_l_12_24_w * b_l_24_26_w)) * 180) / math.pi
                #print('b_angle_24_w', b_angle_24_w_10)

                # angle_25_w - 23, 25, 27
                l_angle_25_w_10 = (math.acos(
                    (math.pow(l_l_23_25_w, 2) + math.pow(l_l_25_27_w, 2) - math.pow(l_l_23_27_w, 2)) / (
                            2 * l_l_23_25_w * l_l_25_27_w)) * 180) / math.pi
                #print('l_angle_25_w', l_angle_25_w_10)

                # angle_26_v - 24, 26, 28
                l_angle_26_w_10 = (math.acos(
                    (math.pow(l_l_24_26_w, 2) + math.pow(l_l_26_28_w, 2) - math.pow(l_l_24_28_w, 2)) / (
                            2 * l_l_24_26_w * l_l_26_28_w)) * 180) / math.pi
                #print('l_angle_26_w', l_angle_26_w_10)

                # angle_12_w -  14, 12, 24
                s_angle_12_w_10 = (math.acos(
                    (math.pow(s_l_14_12_w, 2) + math.pow(s_l_12_24_w, 2) - math.pow(s_l_14_24_w, 2)) / (
                            2 * s_l_14_12_w * s_l_12_24_w)) * 180) / math.pi
                #print('s_angle_12_w', s_angle_12_w_10)

                # angle_11_w -  13, 11, 23
                s_angle_11_w_10 = (math.acos(
                    (math.pow(s_l_13_11_w, 2) + math.pow(s_l_11_23_w, 2) - math.pow(s_l_13_23_w, 2)) / (
                            2 * s_l_13_11_w * s_l_11_23_w)) * 180) / math.pi
                #print('s_angle_11_w', s_angle_11_w_10)

                #print("print_baanu_framecount_v_now", framecount, "print_dic_baanu_v_now", dic_v_10)

                dic_w_10 = {'angle_13_w': angle_13_w_10, 'angle_14_w': angle_14_w_10, 'b_angle_23_w': b_angle_23_w_10,
                            'b_angle_24_w': b_angle_24_w_10, 'l_angle_25_w': l_angle_25_w_10,
                            'l_angle_26_w': l_angle_26_w_10, 's_angle_12_w': s_angle_12_w_10,'s_angle_11_w': s_angle_11_w_10}
                
                
                #print("print_baanu_framecount_v_now", framecount, "print_dic_baanu_v_now", dic_v_10)
                #print("print_baanu_framecount_w ssss", framecount_w,"print_dic_baanu_w", dic_w_10)

                #webcam_dic = {}
                #webcam_dic['id'] = framecount_w
                webcam_dic[framecount_w] = dic_w_10
                ##print('webcam_dic', webcam_dic)

                #ans_frame_10 = ((dic_v_10['angle_13_v'] - dic_w_10['angle_13_w']) + (dic_v_10['angle_14_v'] - dic_w_10['angle_14_w']) + (dic_v_10['b_angle_23_v'] - dic_w_10['b_angle_23_w']) + (dic_v_10['b_angle_24_v'] - dic_w_10['b_angle_24_w']) + (dic_v_10['l_angle_25_v'] - dic_w_10['l_angle_25_w']) + (dic_v_10['l_angle_26_v'] - dic_w_10[ 'l_angle_26_w']))
                #val1 = dic_v_10['angle_13_v'] - dic_w_10['angle_13_w']
                #print('val1',val1)
                #val2 = dic_v_10['angle_14_v'] - dic_w_10['angle_14_w']
                #print('val2', val2)
                #val3 = dic_v_10['b_angle_23_v'] - dic_w_10['b_angle_23_w']
                #print('val3', val3)
                #val4 = dic_v_10['b_angle_24_v'] - dic_w_10['b_angle_24_w']
                #print('val4', val4)
                #val5 = dic_v_10['l_angle_25_v'] - dic_w_10['l_angle_25_w']
                #print('val5', val5)
                #val6 = dic_v_10['l_angle_26_v'] - dic_w_10[ 'l_angle_26_w']
                #print('val6', val6)
                #dic_val = {'val1':val1,'val2':val2,'val3':val3,'val4':val4,'val5':val5,'val6': val6}

                
                if framecount_w in list(video_dic.keys()):
                    pass
                elif lframecount in list(webcam_dic.keys()):
                    framecount_w = lframecount   
                else:
                    continue
                
                ang_fr10_ang13 = video_dic[framecount_w]['angle_13_v'] - webcam_dic[framecount_w]['angle_13_w']
                # print('ang_fr10_ang13', ang_fr10_ang13)
                ang_fr10_ang14 = video_dic[framecount_w]['angle_14_v'] - webcam_dic[framecount_w]['angle_14_w']
                # print('ang_fr10_ang14', ang_fr10_ang14)
                ang_fr10_b_ang23 = video_dic[framecount_w]['b_angle_23_v'] - webcam_dic[framecount_w]['b_angle_23_w']
                # print('ang_fr10_b_ang23', ang_fr10_b_ang23)
                ang_fr10_b_ang24 = video_dic[framecount_w]['b_angle_24_v'] - webcam_dic[framecount_w]['b_angle_24_w']
                # print('ang_fr10_b_ang24', ang_fr10_b_ang24)
                ang_fr10_l_ang25 = video_dic[framecount_w]['l_angle_25_v'] - webcam_dic[framecount_w]['l_angle_25_w']
                # print('ang_fr10_l_ang25', ang_fr10_l_ang25)
                ang_fr10_l_ang26 = video_dic[framecount_w]['l_angle_26_v'] - webcam_dic[framecount_w]['l_angle_26_w']
                # print('ang_fr10_l_ang26', ang_fr10_l_ang26)
                # angle_12_v -  14, 12, 24
                # angle_11_v -  13, 11, 23
                ang_fr10_l_ang12 = video_dic[framecount_w]['s_angle_12_v'] - webcam_dic[framecount_w]['s_angle_12_w']
                # print('ang_fr10_l_ang12', ang_fr10_l_ang12)
                ang_fr10_l_ang11 = video_dic[framecount_w]['s_angle_11_v'] - webcam_dic[framecount_w]['s_angle_11_w']
                # print('ang_fr10_l_ang11', ang_fr10_l_ang11)

                dic_ang_diff_f10 = {'diff_left_elbow_ang13': ang_fr10_ang13, 'dif_right_elbow_ang14': ang_fr10_ang14,
                                    'diff_left_hip_ang23': ang_fr10_b_ang23, 'diff_right_hip_ang24': ang_fr10_b_ang24,
                                    'diff_left_knee_ang25': ang_fr10_l_ang25, 'diff_right_knee_ang26': ang_fr10_l_ang26,
                                    'diff_right_shoulder_ang12': ang_fr10_l_ang12, 'diff_left_shoulder_ang11': ang_fr10_l_ang11}
                                    
                ans_frame_10 = ang_fr10_ang13 + ang_fr10_ang14 + ang_fr10_b_ang23 +ang_fr10_b_ang24 +ang_fr10_l_ang25+ang_fr10_l_ang26 + ang_fr10_l_ang12 + ang_fr10_l_ang11
                
                
                #print("print_baanu_framecount_v_now", framecount, "print_dic_baanu_v_now", webcam_dic)
                #print("print_baanu_framecount_w ssss", framecount_w,"print_dic_baanu_w", video_dic)
                print('ans_frame_------------------------> ',framecount_w,'------------------------------->', ans_frame_10)

                dic_ang_diff[framecount_w] = ans_frame_10    #save all frame results
                print('dic_ang_diff', dic_ang_diff)

                dic_partial_ang_diff[framecount_w] = dic_ang_diff_f10


                #dict_angle['id'] = framecount_w
                #dict_angle['dic_val'] = dic_val
                #print('dict_angle', dict_angle)

        except Exception as e5:
        #else :
            print("except6", e5)
                     # -------------------------------------------------------------------------------------------------




@app.route('/video_feed')
def video_feed():
    return Response(gen_frames_video(), mimetype='multipart/x-mixed-replace; boundary=frame')

@app.route('/webcam_feed')
def webcam_feed():
    return Response(gen_frames_webcam(), mimetype='multipart/x-mixed-replace; boundary=frame')

if __name__ == "__main__":
    app.run(debug=True)
