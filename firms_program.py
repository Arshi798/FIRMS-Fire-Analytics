import requests
import pandas as pd

map_key='Put your Map_Key here'

satellite_sources={1:'VIIRS_SNPP_NRT',2:'VIIRS_NOAA20_NRT',3:'MODIS_NRT'} #تعیین کردن ماهواره های در دسترس

#---------------step1--------------------------------------------
def check_map_key_status(map_key:str):  #این تابع برای چک کردن وضعیت لینک برای سایت FIRMS است.
    url=f"https://firms.modaps.eosdis.nasa.gov/mapserver/mapkey_status/?MAP_KEY={map_key}"
    print('checking map_key status....')

    try:
        response=requests.get(url)  #درخواست برای گرفتن داده از سایت و ریختن توی این متغیر
        if response.status_code==200:
            data=response.json()   #اگه لینک درست بود اطلاعات رو به صورت json میریزیم داخل متعیر دیگه

            s=pd.Series(data)  #برای نمایش بهتر json رو به series تبدیل میکنیم.
            print('map_key status:')
            print(s) #نمایش درست
            return s
        else: #اگه درخواست فرستادیم و ا=شکست خورد،ممکنه از api باشه پس اینکارو میکنیم تا متوجه بششیم مشکل کجاس
            print('API Error')
            print(f'status code:{response.status_code}')
            print(f'response text: {response.text}')
            return None
    except Exception as e:
        print('Communication error!!',e)
        return None
#------------------step2--------------------------------------------
def get_data_availability(map_key:str):  #این تابع لیست سنسور ها و بازه تاریخی در دسترس را میدهد
    data_url=f"https://firms.modaps.eosdis.nasa.gov/api/data_availability/csv/{map_key}/all"  #گرفتن همه اطلاعات
    print('Getting information....')

    data_frame=pd.read_csv(data_url)  #از لینک بالا دیتا میگیره و به صورت مرتب و جدول بدی شده با استافده از کتابخونه panda اینکارو میکنه

    print(f'The first few rows data_availability:\n{data_frame.head()}\n')
    return data_frame
#-----------------------step3---------------------------------------
def get_area_fires(map_key:str,source:str= "VIIRS_SNPP_NRT",area_coords:str='44,25,63,40',day_range:int=3): #این تابع برای گرفتن ماهواره،مختصات جغرافیایی و مدت زمان مورد نظر است
    area_url=(f"https://firms.modaps.eosdis.nasa.gov/api/area/csv/"
        f"{map_key}/{source}/{area_coords}/{day_range}")
    
    print('getting area data.........')
    print(f'URL:{area_url}')

    data_frame=pd.read_csv(area_url)

    print(f'Rows:{len(data_frame)}')
    print('The first few rows of fire data:')
    print(data_frame.head())

    return data_frame
#----------------------------step4--------------------------------------
def ask_user_inputs():  #تابع گرفتن ورودی از کاربر
    while True:
        print('\nAvailable Satellite Sensors:')  #نمایش سنسور های در دسترس
        for num,name in satellite_sources.items():
            print(f'{num} -> {name}')
            
        try:
            sources_num=int(input('Please select the desired sensor number:')) #گرفتن سنسور مورد نظر کاربر
            if sources_num not in satellite_sources:
                raise ValueError('Invalid number!')
            source = satellite_sources[sources_num] #
            break
        except:
             print("Invalid input! Please enter one of the numbers above.\n")

    while True:
        area_coords=input('Please enter the desired coordinates( for example: "44.0,25.0,63.0,40.0"):').strip()
        try:
            if not area_coords:
                raise ValueError('Empty input')
            parts=area_coords.split(',')

            if len(parts)!=4: #اگه تعداد ورودی 4 بخش نبود ارور میده
                raise ValueError("Coordinates must include exactly 4 values") # برای چک کردن اعشاری بودن
            for p in parts:
                float(p)  #اگه خطا بده ینی ورودی درست نبوده
            break #اگه مختصات درست بود از حلقه خارج بشه
        except:
            print("Invalid coordinate format! Please try again.\n")
    while True:        
        day_input=input('Please enter day range (example: 3): ').strip() #گرفتن تعداد روز مورد نظر

        try:
            if not day_input:
                raise ValueError('Empty input')
            
            day_range=int(day_input)

            if day_range<=0:
                raise ValueError('must be positive')
            
            break
        except:
            print("Invalid day range! Please enter a positive integer.\n")
        
    return source, area_coords,day_range     
#----------------------------step5--------------------------------------
if __name__=='__main__':  #برای وقتی که این فایل به صورت مستقیم اجرا می‌شود
    status_series=check_map_key_status(map_key)

    if status_series is not None:
        availability_data_frame=get_data_availability(map_key)  #اگه در وضعیت درست بودیم
        source, area_coords, day_range = ask_user_inputs() #گرفتن ورودی ها از کاربر در اینحا رخ میدهد

        area_data_frame = get_area_fires(map_key, source, area_coords, day_range)
        
        filtered_data_frame=area_data_frame[area_data_frame['confidence']=='h'] #نقاط آتشی که اطمینان رخدادشون بالای 80 هست رو فیلتر میکینم

        availability_data_frame.to_csv("availability_data.csv", index=False, encoding='utf-8-sig')  #این بخش برای ذخیزه فایل های اکسل است
        area_data_frame.to_csv("area_fires_data.csv", index=False, encoding='utf-8-sig')
        filtered_data_frame.to_csv("fires_high_confidence.csv", index=False, encoding='utf-8-sig')

        print("\nCSV files saved:")
        print(" - availability_data.csv")
        print(" - area_fires_data.csv")
        print(" - fires_high_confidence.csv")


    else:
        print('MAP_KEY invalid. Cannot continue.')


        







        


