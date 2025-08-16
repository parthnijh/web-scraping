from bs4 import BeautifulSoup
import requests
import time
def find_jobs():

        html_text=requests.get("https://www.timesjobs.com/candidate/job-search.html?searchType=personalizedSearch&from=submit&searchTextSrc=&searchTextText=&txtKeywords=python&txtLocation=").text
        soup=BeautifulSoup(html_text,"lxml")
        jobs=soup.find_all("li",class_="clearfix job-bx wht-shd-bx")


        for job in jobs:
                company_name=job.find("h3",class_="joblist-comp-name").text.replace(" ","")
                company_skills=job.find("div",class_="more-skills-sections").text.replace("\t","")
                more_skills=job.find("div",class_="applied-dtl clearfix").a['href']
                print(f"company name {company_name.strip()},company skills {company_skills.strip()}")
                print("view more",more_skills)
                print("------------------------------------------------------------------------------")

if __name__=="__main__":
        while True:
                find_jobs()
                time_wait=10
                print(f"waiting {time_wait} minutes")
                time.sleep(time_wait*60)