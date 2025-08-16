import requests
from bs4 import BeautifulSoup
def job_desc(url):
    html_text=requests.get(url).text
    soup=BeautifulSoup()
    details=soup.find("div",class_="jd-company-details")
    details.find


def get_info(pages=3):
    for i in range(1,pages+1):
        url=requests.get(f"https://www.timesjobs.com/candidate/job-search.html?from=submit&luceneResultSize=25&txtKeywords=python&postWeek=60&searchType=personalizedSearch&actualTxtKeywords=python&searchBy=0&rdoOperator=OR&pDate=I&sequence=2&startPage={i}").text
        soup=BeautifulSoup()
        jobs=soup.find_all("li",class_="clearfix job-bx wht-shd-bx")
        for job in jobs:
            company_name=job.find("h3",class_="joblist-comp-name").text.strip().replace(" ","")
            more_info=job.find("div",class_="applied-dtl clearfix").a["href"]
            job_desc(more_info)



html_text=requests.get("https://www.timesjobs.com/candidate/job-search.html?searchType=personalizedSearch&from=submit&searchTextSrc=&searchTextText=&txtKeywords=python&txtLocation=").text
soup=BeautifulSoup(html_text,"lxml")
job=soup.find("li",class_="clearfix job-bx wht-shd-bx")
url=job.find("div",class_="applied-dtl clearfix").a["href"]
html_text1=requests.get(url).text
soup=BeautifulSoup(html_text1,"lxml")
details=soup.find("div",class_="jd-company-details")
lists=details.find_all("li")
if "to" in lists.text:
    print(lists.text.strip())