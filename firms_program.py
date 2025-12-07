import requests
import pandas as pd

map_key='YOUR_MAP_KEY_HERE'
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
if __name__=='__main__':  #برای وقتی که این فایل به صورت مستقیم اجرا می‌شود
    status_series=check_map_key_status(map_key)

    if status_series is not None:
        availability_data_frame=get_data_availability(map_key)  #اگه در وضعیت درست بودیم
        area_data_frame=get_area_fires(map_key)
        
        filtered_data_frame=area_data_frame[area_data_frame['confidence']=='h'] #نقاط آتشی که اطمینان رخدادشون بالای 80 هست رو فیلتر میکینم

        availability_data_frame.to_csv("availability_data.csv",index=False,encoding='utf-8-sig') #این بخش برای ذخیره در فایل اکسل است
        print("Filtered rows (only high confidence):")
        print(filtered_data_frame.head())
        filtered_data_frame.to_csv("fires_confidence80_up.csv",index=False,encoding='utf-8-sig')

        print(' CSV files saved: availability_data.csv , area_fires_data.csv')

    else:
        print('Because map_key is not working properly, they do not perform the next steps.')



        







        


