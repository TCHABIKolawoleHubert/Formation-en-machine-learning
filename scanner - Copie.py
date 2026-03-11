import cv2
import numpy as np
import tkinter as tk
from tkinter import filedialog, ttk
from PIL import Image, ImageTk
from pdf2image import convert_from_path  # 📄 Convertir les PDF en images

def preprocess_image(image):
    """Convertir une image en niveaux de gris, flouter et détecter les contours."""
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    blurred = cv2.GaussianBlur(gray, (5, 5), 0)
    edges = cv2.Canny(blurred, 50, 150)
    return edges

def find_document_contour(edges):
    """Trouver le contour principal du document."""
    contours, _ = cv2.findContours(edges, cv2.RETR_LIST, cv2.CHAIN_APPROX_SIMPLE)
    contours = sorted(contours, key=cv2.contourArea, reverse=True)
    for contour in contours:
        epsilon = 0.02 * cv2.arcLength(contour, True)
        approx = cv2.approxPolyDP(contour, epsilon, True)
        if len(approx) == 4:
            return approx
    return None

def get_transformed_image(image, contour):
    """Transformer la perspective du document détecté."""
    points = np.array([contour[i][0] for i in range(4)], dtype=np.float32)
    s = points.sum(axis=1)
    diff = np.diff(points, axis=1)
    ordered_points = np.array([points[np.argmin(s)], points[np.argmin(diff)], 
                               points[np.argmax(s)], points[np.argmax(diff)]], dtype=np.float32)
    
    width, height = 500, 700
    dst = np.array([[0, 0], [width - 1, 0], [width - 1, height - 1], [0, height - 1]], dtype=np.float32)
    M = cv2.getPerspectiveTransform(ordered_points, dst)
    warped = cv2.warpPerspective(image, M, (width, height))
    return warped

def scan_document(image):
    """Scanner le document depuis une image."""
    edges = preprocess_image(image)
    document_contour = find_document_contour(edges)
    if document_contour is None:
        status_label.config(text="⚠️ Document non détecté", foreground="red")
        return None
    scanned = get_transformed_image(image, document_contour)
    scanned_gray = cv2.cvtColor(scanned, cv2.COLOR_BGR2GRAY)
    scanned_bw = cv2.adaptiveThreshold(scanned_gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                                       cv2.THRESH_BINARY, 11, 2)
    cv2.imwrite("scanned_document.png", scanned_bw)
    status_label.config(text="✅ Document scanné avec succès", foreground="green")
    return scanned_bw

def open_file():
    """Ouvrir une image ou un PDF et lancer le scan."""
    file_path = filedialog.askopenfilename(filetypes=[("Image & PDF", "*.jpg;*.png;*.jpeg;*.pdf")])
    
    if file_path:
        if file_path.lower().endswith(".pdf"):
            images = convert_from_path(file_path)  # Convertir le PDF en images
            if images:
                image = np.array(images[0])  # Prendre la première page
                image = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)
            else:
                status_label.config(text="⚠️ Erreur de conversion PDF", foreground="red")
                return
        else:
            image = cv2.imread(file_path)
        
        scanned_image = scan_document(image)
        if scanned_image is not None:
            scanned_image = Image.fromarray(scanned_image)
            scanned_image = ImageTk.PhotoImage(scanned_image)
            label_img.config(image=scanned_image)
            label_img.image = scanned_image

# 🖥️ Interface graphique
root = tk.Tk()
root.title("Scanner de Documents (Image & PDF)")
root.geometry("600x800")
root.configure(bg="#f0f0f0")

# 💡 Style
style = ttk.Style()
style.configure("TButton", font=("Helvetica", 14), padding=10, background="#0052cc", foreground="white")

# 🎨 Titre
title_label = tk.Label(root, text="📄 Scanner de Documents", font=("Helvetica", 20, "bold"), bg="#f0f0f0", fg="#333")
title_label.pack(pady=15)

# 📂 Bouton pour ouvrir une image ou un PDF
btn_open = ttk.Button(root, text="📂 Ouvrir une Image ou un PDF", command=open_file)
btn_open.pack(pady=10)

# 🖼️ Cadre pour afficher l'image
frame = tk.Frame(root, bg="white", bd=2, relief="groove")
frame.pack(pady=15, padx=20, fill="both", expand=True)

label_img = tk.Label(frame, bg="white")
label_img.pack(padx=10, pady=10, fill="both", expand=True)

# 🔔 Label pour afficher l'état du scan
status_label = tk.Label(root, text="", font=("Helvetica", 12), bg="#f0f0f0", fg="black")
status_label.pack(pady=10)

# ▶️ Lancer l'interface
root.mainloop()
