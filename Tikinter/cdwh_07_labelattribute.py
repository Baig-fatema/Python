import tkinter as tk
#LABEL ATTRIBUTE
window=tk.Tk()
window.title("Label and pack Attribute")
window.geometry("600x400")
#important label a\options
#text
#bd =  back ground
#fg  = foreground
#bg  = back ground
# font 
#padx= padding on x
#pad y= padding on y
#relief = how boarder looks  styling =SUNKIN,RAISED,GROVEE,RIDGE

label=tk.Label(text='''Khan began his on-camera acting debut in 1987 at \n the age of 21 by guest starring in various \n Indian serial drama soap opera TV shows as \nwell as appearing in numerous television commercials \nand brand advertisements for products. \n  He studied theatre arts and drama during his second year of college after \n participating in numerous school plays. He landed a few acting gigs \n in Delhi, before acting on Indian TV and became popular. Khan came down \n to Mumbai to shoot a TV series with self doubt and under confidence. \n So he came for a year to give it a shot. He began auditioning for starring roles in Hindi movies \n in 1990 after the death of his mother (his father \ndied a decade earlier in 1980). Khan's parents died early, which made him heartbroken in Delhi. Khan decided \nto pursue a full-time acting career and relocating to Mumbai to start afresh, hoping to enjoy acting and \novercome the dejecting death of his parents, as there \nwas nothing for him to go back to. He began \nauditioning for starring roles in Hindi movies in 1990 \nafter the death of his mother (his father died a \ndecade earlier in 1980).
''',bg="red",fg="white",padx=111,pady=23,font=("Arial",9,"bold"),borderwidth=3,relief="sunken")

#important pack options
#anchor  = ew,nw,north,south
#side =top,left,bottom,right  default left
#fill =  spreading  x or y
#padx =
#pady =
# label.pack(anchor="se",side="bottom",padx=11,pad=34)
label.pack(side="bottom",fill="x",padx=40,pady=30)

ready=tk.Label(text="Ready",bg="black",fg="white",width="1100",height="2",font=("arial",15,"bold"))
ready.pack(side="bottom")
 
window.mainloop()