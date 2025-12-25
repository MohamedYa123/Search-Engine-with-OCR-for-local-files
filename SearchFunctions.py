#sequential search throw all folders
import os
#Files=[]
import re
from SettingsForm import *
def lookforfiles(dirname,FileName,Files):
    dirc=os.listdir(dirname)
    for dir in dirc:
        dirpath=os.path.join(dirname, dir)
        if os.path.isfile(dirpath):#'.' in dir:#
            dir2=dir.lower()
            if ('.' in  dir2):
                Files.append(dirpath)
                #Wellnames.append(FileName)
        else:
            lookforfiles(dirpath,FileName,Files)
from PIL import Image
import io
def ExtractImageFromBytes(image_bytes):
    image = Image.open(io.BytesIO(image_bytes))
    return image
import fitz
indx=1
def Extractimagesandtextsfromfile(pdf_path):
    global indx
    images=[]
    texts=[]
    doc = fitz.open(pdf_path)
    for page_num in range(len(doc)):
        page = doc[page_num]
        base_image = page.get_pixmap()
        # Extract text
        text = page.get_text("text")
        texts.append(text)
        #print(f"Page {page_num + 1} Text:\n{text}\n")
        # Extract images
       # for _, img in enumerate(page.get_images(full=True)):
       #     xref = img[0]
       #     base_image = doc.extract_image(xref)
        
        img = Image.frombytes("RGB", [base_image.width, base_image.height], base_image.samples)
        image_bytes =img# base_image#["image"]
            #image_ext = base_image["ext"]
        del base_image
        images.append(image_bytes)#ExtractImageFromBytes(image_bytes))
           # with open(f"page_{page_num + 1}_image_{img_index}.{image_ext}", "wb") as f:
           #     f.write(image_bytes)
    print(f"{indx}-Extract data from {pdf_path}, images :{len(images)}")
    indx+=1
    return texts,images
def GetCheckList(IndexDirectory):
    dirc=os.listdir(IndexDirectory)
    ds={}
    for d in dirc:
        d=os.path.join(IndexDirectory,d)
        with open(d, "r", encoding="utf-16") as file:
            text = file.read()
            fi=text.find('\n')
            fname=text[:fi]
            ds[fname]=False
    return ds
def checkifNotAvailable(File,ds):
    if File in ds or File.replace('\\','/') in ds:
        return True
    return False
numimages=0
def indexAllFilesinDirectory(DirectorytoIndex,IndexDirectory,ifAvailableonly=True):
    Files=[]
    filesdict={}
    numimages=0
    ds=GetCheckList(IndexDirectory)
    lookforfiles(DirectorytoIndex,None,Files)
    print(f'\n\nNum of files found: {len(Files)}\n\n')
    for File in Files:
        if ifAvailableonly:
            if checkifNotAvailable(File,ds):
                continue
        ts=File.split(".")
        if len(ts)>1 :
            pt=ts[-1].lower()
            if 'pdf' in pt:
                #pdf file
                texts,images=Extractimagesandtextsfromfile(File)
                numimages+=len(images)
                filesdict[File]=(texts,images)
            elif 'jpg' in pt or 'png' in pt or 'jpeg' in pt or 'webp' in pt:
                #assume image file
                image = Image.open(File)
                filesdict[File]=([],[image])
                numimages+=1
                print(f"Extracted data from {File}")
            elif 'txt' in pt or 'text' in pt or 'csv' in pt or 'py' in pt:
                with open(File,'r') as f:
                    filesdict[File]=([f.read()],[])
    print(f"\n\nImages Found in total {numimages}\n\n")
    return filesdict
#read images and convert everything into text
from PIL import Image
import pytesseract
indx2=1
def convertindexintotexts(filesdict):
    global indx2
    pytesseract.pytesseract.tesseract_cmd = "C:\\Program Files\\Tesseract-OCR\\tesseract.exe" 
    Dictfilesbuttexts={}
    for File in filesdict:
        text=f"{File.replace('\\','/')}\n"
        texts,images=filesdict[File]
        for t in texts:
            text+=f'{t}\n'
        for image in images:
            t = pytesseract.image_to_string(image, lang="ara+eng")
            text+=f'{t}\n'
        print(f"{indx2}-{File} has been deconded")
        Dictfilesbuttexts[File]=text
        images.clear()
        texts.clear()
        indx2+=1
    filesdict.clear()
    del filesdict
    return Dictfilesbuttexts

from random import randint as rnd
def saveIndices(Dictfilesbuttexts,IndexPath):
    for File in Dictfilesbuttexts:
        filetext=Dictfilesbuttexts[File]
        jh=f'{File.replace('/','\\').split('\\')[-1].replace('.','-')} index-{rnd(1000000000,4000000000)} .txt'
        jh=os.path.join(IndexPath,jh)
        with open(jh,'w',encoding="utf-16") as f:
            print(f"{jh} has been saved")
            f.write(filetext)


def doEverthing(DirectorytoIndex,IndexDirectory):
    """
    this function indexes text and text in images for all files in the dictionary
    """
    filesdict=indexAllFilesinDirectory(DirectorytoIndex,IndexDirectory)
    Dictfilesbuttexts=convertindexintotexts(filesdict)
    saveIndices(Dictfilesbuttexts,IndexDirectory)
    Dictfilesbuttexts.clear()
    del Dictfilesbuttexts

replacpart1=['٠','١','٢','٣','٤','٥','٦','٧','٨','٩',' ','ال']
replacpart2=['0','1','2','3','4','5','6','7','8','9','','']
replacpart_1='أإآيئنةسشثخحج'
replacpart_2='اااىننهسسنححح'
def clean_text(text):
    return re.sub(r'[^a-zA-Z0-9\u0600-\u06FF,\[\]\-\.\(\)]', '', text)
def PrepareWord(word):
    word=word.lower().strip()
    #rEMOVE SPACES
    word=word.replace(' ','')
    #replace list
    for i in range(len(replacpart1)):
        part1=replacpart1[i]
        part2=replacpart2[i]
        word=word.replace(part1,part2)
    for i in range(len(replacpart_1)):
        part1=replacpart_1[i]
        part2=replacpart_2[i]
        word=word.replace(part1,part2)
    word=clean_text(word)
    return word
def is_path_inside_folder(file_path, folder_path):
    # Get the common path between the file and folder
    common = os.path.commonpath([file_path, folder_path])
    return common == os.path.abspath(folder_path)
import os
def Search(IndexDirectory,Word,fromname=True,fromcontent=True):
    SearchResult={}
    words=Word.replace('-',' ').replace('.',' ').split(' ')
    #try splitting word into mini words
    i=0
    for w in words:
        words[i]=PrepareWord(w)
        i+=1
    word=PrepareWord(Word)
    if len(word)<1:
        return SearchResult,False
    dirc=os.listdir(IndexDirectory)
    for d in dirc:

        dsmall=PrepareWord(d)
        d=os.path.join(IndexDirectory,d)
        with open(d, "r", encoding="utf-16") as file:
                    text = file.read()
                    fi=text.find('\n')
                    fname=text[:fi]
                    if not is_path_inside_folder(fname,Settings["Directory"]):
                        continue
        if fromname:
            if word in dsmall:
                with open(d, "r", encoding="utf-16") as file:
                    text = file.read()
                    fi=text.find('\n')
                    fname=text[:fi]
                    SearchResult[fname]=True
            
        if fromcontent:
            with open(d, "r", encoding="utf-16") as file:
                text = file.read()  # Read all text
                fi=text.find('\n')
                fname=text[:fi]
                text=text[fi+1:]
                text=PrepareWord(text)
                with open(f'h.txt','w',encoding="utf-16") as f:
                    f.write(text)
                if word in text:
                    SearchResult[fname]=True
                else:
                    tot=0
                    for w in words:
                        if w in text:
                            tot+=1
                    if tot==len(words):
                        SearchResult[fname]=True
    return SearchResult,True

