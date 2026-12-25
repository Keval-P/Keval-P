<h1 align="center">Keval Pandya 👋 AI/ML Engineer</h1>

<p align="center"><b>AI/ML Engineer · Computer Vision · GPU Inference · Edge AI · TensorRT · DeepStream · NVIDIA Jetson</b></p>

<p align="center">Keval Pandya on the web: <a href="https://github.com/Keval-P">Keval-P</a> on GitHub · <a href="https://www.linkedin.com/in/keval-pandya-ai-ml-engineer">keval-pandya-ai-ml-engineer</a> on LinkedIn · <a href="https://ai.stackexchange.com/users/78733/keval-pandya">keval-pandya</a> on AI Stack Exchange · <a href="https://keval-p.github.io/">keval-p.github.io</a></p>

<p align="center">
<a href="https://keval-p.github.io/"><img alt="Keval Pandya portfolio" src="https://img.shields.io/badge/Portfolio-000000?style=for-the-badge&labelColor=000000&logo=githubpages&logoColor=DC1D47" /></a>
<a href="https://www.linkedin.com/in/keval-pandya-ai-ml-engineer"><img alt="Keval Pandya on LinkedIn" src="https://img.shields.io/badge/LinkedIn-000000?style=for-the-badge&labelColor=000000&logo=linkedin&logoColor=DC1D47" /></a>
<a href="https://ai.stackexchange.com/users/78733/keval-pandya"><img alt="Keval Pandya on AI Stack Exchange" src="https://img.shields.io/badge/AI_Stack_Exchange-000000?style=for-the-badge&labelColor=000000&logo=stackexchange&logoColor=DC1D47" /></a>
<a href="https://github.com/Keval-P"><img alt="Keval Pandya on GitHub" src="https://img.shields.io/badge/GitHub-000000?style=for-the-badge&labelColor=000000&logo=github&logoColor=DC1D47" /></a>
</p>

<p align="center"><img src="https://komarev.com/ghpvc/?username=Keval-P&label=Profile+Views&color=DC1D47&style=for-the-badge&labelColor=000000" alt="Profile views" /></p>

<h2>👋 About</h2>

<p>I am <b>Keval Pandya</b>, an AI/ML engineer at WebOccult Technologies in Ahmedabad, India. For the past 3 years I have
designed, built and deployed production AI systems across computer vision, GPU inference and edge AI. My focus is the
part that comes after training: making a model fast, accurate and stable on real hardware, with real cameras, all day.</p>

<p><b>I work end to end.</b> I train and fine-tune models, convert them from PyTorch to ONNX, fix the graph when an export
does not convert cleanly, build FP32 and FP16 TensorRT engines and check their accuracy against the original model. Then I
ship them on RTX GPUs, NVIDIA Jetson Orin and Xavier, and smaller edge devices such as Sony IMX500, Coral Edge TPU and
Raspberry Pi.</p>

<p><b>Most of my work is real-time, multi-camera video analytics.</b> I build DeepStream and GStreamer pipelines in Python
and C++ that run detection, tracking, re-identification, OCR and face recognition on many streams at once, and I connect
them to the rest of the system with Docker, Kubernetes, RabbitMQ, Kafka, Redis and MongoDB.</p>

<p><b>I care about speed that I can measure.</b> I profile with Nsight Systems, Nsight Compute and trtexec before I change
anything. I keep frames on the GPU from hardware decode to inference, write CUDA pre- and post-processing with PyCUDA when
the standard path is too slow, and use pinned memory, CUDA streams and preallocated buffers to raise throughput and keep
VRAM under control.</p>

<p><b>Beyond vision,</b> I fine-tune vision-language models with 4-bit quantisation and build LLM and RAG services with
FastAPI, Qdrant and vLLM. I hold two NVIDIA-Certified Associate certifications, AI Infrastructure and Operations and
Generative AI LLMs, and the TensorFlow Developer Certificate.</p>

<p><b>I give back to the community.</b> I contribute fixes to open-source projects such as Hugging Face Transformers,
Ultralytics, Netmiko and Aravis, and I answer questions on AI Stack Exchange, where I ranked 10th by reputation in 2024.</p>

<h2>⚙️ What I do</h2>
<ul>
  <li><b>Computer vision and edge AI, end to end.</b> I take a model from training to the device: I train and fine-tune it, convert it from PyTorch to ONNX, optimise it with TensorRT and roll it out on the target hardware, from RTX GPUs and NVIDIA Jetson to NPUs such as Sony IMX500, Coral Edge TPU and Axelera, and Raspberry Pi.</li>
  <li><b>GPU inference optimisation.</b> I profile first, with Nsight Systems, Nsight Compute and trtexec, and then remove the slowest step. I keep frames on the GPU from NVDEC decode through pre- and post-processing, and I use pinned memory, CUDA streams and preallocated GPU buffers to raise throughput and keep VRAM under control.</li>
  <li><b>Model and graph work.</b> I edit ONNX graphs by hand when an export does not convert cleanly: node fusion, operator simplification and dynamic-shape fixes. I build FP32 and FP16 TensorRT engines and check accuracy against the FP32 baseline before anything is deployed.</li>
  <li><b>Multi-camera pipelines.</b> I build DeepStream and GStreamer pipelines in Python and C++ that run detection, tracking, re-identification, OCR and face recognition across many camera streams in real time.</li>
  <li><b>Edge-to-cloud architecture.</b> I design the system around the model as well: multi-camera inference and event processing with Docker, Kubernetes and the NVIDIA GPU Operator, with RabbitMQ and Kafka for messaging and Redis and MongoDB for state and storage.</li>
  <li><b>VLM and LLM systems.</b> I fine-tune vision-language models with 4-bit quantisation (Unsloth) and build LLM and RAG services with FastAPI, Qdrant and FAISS. I track experiments with MLflow and W&amp;B.</li>
</ul>

<h2>🧰 Skills</h2>

<h3>📁 Programming Languages</h3>
<div>
<img alt="Python" src="https://img.shields.io/badge/Python-000000?style=for-the-badge&labelColor=000000&logo=python&logoColor=DC1D47" />
<img alt="C" src="https://img.shields.io/badge/C-000000?style=for-the-badge&labelColor=000000&logo=c&logoColor=DC1D47" />
<img alt="C++" src="https://img.shields.io/badge/CPP-000000?style=for-the-badge&labelColor=000000&logo=cplusplus&logoColor=DC1D47" />
<img alt="Bash" src="https://img.shields.io/badge/Bash-000000?style=for-the-badge&labelColor=000000&logo=gnubash&logoColor=DC1D47" />
<img alt="CUDA C++" src="https://img.shields.io/badge/CUDA_C++-000000?style=for-the-badge&labelColor=000000&logo=nvidia&logoColor=DC1D47" />
</div>

<h3>🤖 Deep Learning Frameworks</h3>
<div>
<img alt="PyTorch" src="https://img.shields.io/badge/PyTorch-000000?style=for-the-badge&labelColor=000000&logo=pytorch&logoColor=DC1D47" />
<img alt="PyTorch Lightning" src="https://img.shields.io/badge/PyTorch-Lightning-000000?style=for-the-badge&labelColor=000000&logo=pytorchlightning&logoColor=DC1D47" />
<img alt="TensorFlow" src="https://img.shields.io/badge/TensorFlow-000000?style=for-the-badge&labelColor=000000&logo=tensorflow&logoColor=DC1D47" />
<img alt="TensorFlow Lite" src="https://img.shields.io/badge/TensorFlow-Lite-000000?style=for-the-badge&labelColor=000000&logo=tensorflow&logoColor=DC1D47" />
<img alt="PaddlePaddle" src="https://img.shields.io/badge/PaddlePaddle-000000?style=for-the-badge&labelColor=000000&logo=paddlepaddle&logoColor=DC1D47" />
<img alt="DeepSpeed" src="https://img.shields.io/badge/DeepSpeed-000000?style=for-the-badge&labelColor=000000&logo=deepspeed&logoColor=DC1D47" />
<img alt="Unsloth" src="https://img.shields.io/badge/Unsloth-000000?style=for-the-badge&labelColor=000000&logo=unsloth&logoColor=DC1D47" />
<img alt="Keras" src="https://img.shields.io/badge/Keras-000000?style=for-the-badge&labelColor=000000&logo=keras&logoColor=DC1D47" />
</div>

<h3>⚡ Model Optimization &amp; Inference</h3>
<div>
<img alt="TensorRT" src="https://img.shields.io/badge/TensorRT-000000?style=for-the-badge&labelColor=000000&logo=nvidia&logoColor=DC1D47" />
<img alt="Triton" src="https://img.shields.io/badge/Triton-000000?style=for-the-badge&labelColor=000000&logo=triton&logoColor=DC1D47" />
<img alt="Numba" src="https://img.shields.io/badge/Numba-000000?style=for-the-badge&labelColor=000000&logo=numba&logoColor=DC1D47" />
<img alt="CuPy" src="https://img.shields.io/badge/CuPy-000000?style=for-the-badge&labelColor=000000&logo=cupy&logoColor=DC1D47" />
<img alt="ONNX" src="https://img.shields.io/badge/ONNX-000000?style=for-the-badge&labelColor=000000&logo=onnx&logoColor=DC1D47" />
<img alt="ONNX Runtime" src="https://img.shields.io/badge/ONNX-Runtime-000000?style=for-the-badge&labelColor=000000&logo=onnx&logoColor=DC1D47" />
<img alt="CUDA" src="https://img.shields.io/badge/CUDA-000000?style=for-the-badge&labelColor=000000&logo=nvidia&logoColor=DC1D47" />
<img alt="PyCUDA" src="https://img.shields.io/badge/PyCUDA-000000?style=for-the-badge&labelColor=000000&logo=nvidia&logoColor=DC1D47" />
<img alt="CV-CUDA" src="https://img.shields.io/badge/CV--CUDA-000000?style=for-the-badge&labelColor=000000&logo=nvidia&logoColor=DC1D47" />
<img alt="TensorRT-LLM" src="https://img.shields.io/badge/TensorRT--LLM-000000?style=for-the-badge&labelColor=000000&logo=nvidia&logoColor=DC1D47" />
<img alt="cuDNN" src="https://img.shields.io/badge/cuDNN-000000?style=for-the-badge&labelColor=000000&logo=nvidia&logoColor=DC1D47" />
<img alt="cuBLAS" src="https://img.shields.io/badge/cuBLAS-000000?style=for-the-badge&labelColor=000000&logo=nvidia&logoColor=DC1D47" />
<img alt="NVML" src="https://img.shields.io/badge/NVML-000000?style=for-the-badge&labelColor=000000&logo=nvidia&logoColor=DC1D47" />
<img alt="Nsight Systems" src="https://img.shields.io/badge/Nsight_Systems-000000?style=for-the-badge&labelColor=000000&logo=nvidia&logoColor=DC1D47" />
<img alt="Nsight Compute" src="https://img.shields.io/badge/Nsight_Compute-000000?style=for-the-badge&labelColor=000000&logo=nvidia&logoColor=DC1D47" />
<img alt="ONNX Graph Surgery" src="https://img.shields.io/badge/ONNX_Graph_Surgery-000000?style=for-the-badge&labelColor=000000&logo=onnx&logoColor=DC1D47" />
<img alt="FP16 / 4-bit Quantization" src="https://img.shields.io/badge/FP16_%2F_4--bit_Quantization-000000?style=for-the-badge&labelColor=000000&logo=nvidia&logoColor=DC1D47" />
</div>

<h3>👁️ Computer Vision &amp; Media</h3>
<div>
<img alt="OpenCV" src="https://img.shields.io/badge/OpenCV-000000?style=for-the-badge&labelColor=000000&logo=opencv&logoColor=DC1D47" />
<img alt="Pillow" src="https://img.shields.io/badge/Pillow-000000?style=for-the-badge&labelColor=000000&logo=python&logoColor=DC1D47" />
<img alt="DeepStream" src="https://img.shields.io/badge/DeepStream-000000?style=for-the-badge&labelColor=000000&logo=nvidia&logoColor=DC1D47" />
<img alt="GStreamer" src="https://img.shields.io/badge/GStreamer-000000?style=for-the-badge&labelColor=000000&logo=gstreamer&logoColor=DC1D47" />
<img alt="PaddleOCR" src="https://img.shields.io/badge/PaddleOCR-000000?style=for-the-badge&labelColor=000000&logo=paddlepaddle&logoColor=DC1D47" />
<img alt="CNN" src="https://img.shields.io/badge/CNN-000000?style=for-the-badge&labelColor=000000&logo=python&logoColor=DC1D47" />
<img alt="LSTM" src="https://img.shields.io/badge/LSTM-000000?style=for-the-badge&labelColor=000000&logo=python&logoColor=DC1D47" />
<img alt="YOLO" src="https://img.shields.io/badge/YOLO-000000?style=for-the-badge&labelColor=000000&logo=python&logoColor=DC1D47" />
<img alt="Ultralytics" src="https://img.shields.io/badge/Ultralytics-000000?style=for-the-badge&labelColor=000000&logo=ultralytics&logoColor=DC1D47" />
<img alt="Object Detection" src="https://img.shields.io/badge/Object_Detection-000000?style=for-the-badge&labelColor=000000&logo=python&logoColor=DC1D47" />
<img alt="Segmentation" src="https://img.shields.io/badge/Segmentation-000000?style=for-the-badge&labelColor=000000&logo=python&logoColor=DC1D47" />
<img alt="Object Tracking" src="https://img.shields.io/badge/Object_Tracking-000000?style=for-the-badge&labelColor=000000&logo=python&logoColor=DC1D47" />
<img alt="Re-ID" src="https://img.shields.io/badge/Re--ID-000000?style=for-the-badge&labelColor=000000&logo=python&logoColor=DC1D47" />
<img alt="Face Recognition" src="https://img.shields.io/badge/Face_Recognition-000000?style=for-the-badge&labelColor=000000&logo=python&logoColor=DC1D47" />
<img alt="OCR" src="https://img.shields.io/badge/OCR-000000?style=for-the-badge&labelColor=000000&logo=python&logoColor=DC1D47" />
<img alt="Anomaly Detection" src="https://img.shields.io/badge/Anomaly_Detection-000000?style=for-the-badge&labelColor=000000&logo=python&logoColor=DC1D47" />
<img alt="Optical Flow" src="https://img.shields.io/badge/Optical_Flow-000000?style=for-the-badge&labelColor=000000&logo=python&logoColor=DC1D47" />
</div>

<h3>💬 NLP &amp; LLM</h3>
<div>
<img alt="HuggingFace" src="https://img.shields.io/badge/HuggingFace-000000?style=for-the-badge&labelColor=000000&logo=huggingface&logoColor=DC1D47" />
<img alt="Transformers" src="https://img.shields.io/badge/Transformers-000000?style=for-the-badge&labelColor=000000&logo=huggingface&logoColor=DC1D47" />
<img alt="NLTK" src="https://img.shields.io/badge/NLTK-000000?style=for-the-badge&labelColor=000000&logo=nltk&logoColor=DC1D47" />
<img alt="NLP" src="https://img.shields.io/badge/NLP-000000?style=for-the-badge&labelColor=000000&logo=python&logoColor=DC1D47" />
<img alt="LLM" src="https://img.shields.io/badge/LLM-000000?style=for-the-badge&labelColor=000000&logo=openai&logoColor=DC1D47" />
<img alt="VLM" src="https://img.shields.io/badge/VLM-000000?style=for-the-badge&labelColor=000000&logo=openai&logoColor=DC1D47" />
<img alt="RAG" src="https://img.shields.io/badge/RAG-000000?style=for-the-badge&labelColor=000000&logo=openai&logoColor=DC1D47" />
<img alt="LangChain" src="https://img.shields.io/badge/LangChain-000000?style=for-the-badge&labelColor=000000&logo=langchain&logoColor=DC1D47" />
<img alt="Ollama" src="https://img.shields.io/badge/Ollama-000000?style=for-the-badge&labelColor=000000&logo=ollama&logoColor=DC1D47" />
<img alt="vLLM" src="https://img.shields.io/badge/vLLM-000000?style=for-the-badge&labelColor=000000&logo=vllm&logoColor=DC1D47" />
<img alt="Embeddings" src="https://img.shields.io/badge/Embeddings-000000?style=for-the-badge&labelColor=000000&logo=huggingface&logoColor=DC1D47" />
</div>

<h3>📊 Data Science &amp; Numerical Computing</h3>
<div>
<img alt="NumPy" src="https://img.shields.io/badge/NumPy-000000?style=for-the-badge&labelColor=000000&logo=numpy&logoColor=DC1D47" />
<img alt="Scikit Learn" src="https://img.shields.io/badge/Scikit-Learn-000000?style=for-the-badge&labelColor=000000&logo=scikit-learn&logoColor=DC1D47" />
<img alt="Matplotlib" src="https://img.shields.io/badge/Matplotlib-000000?style=for-the-badge&labelColor=000000&logo=plotly&logoColor=DC1D47" />
</div>

<h3>🌐 Python Frameworks</h3>
<div>
<img alt="Flask" src="https://img.shields.io/badge/Flask-000000?style=for-the-badge&labelColor=000000&logo=flask&logoColor=DC1D47" />
<img alt="FastAPI" src="https://img.shields.io/badge/FastAPI-000000?style=for-the-badge&labelColor=000000&logo=fastapi&logoColor=DC1D47" />
<img alt="Streamlit" src="https://img.shields.io/badge/Streamlit-000000?style=for-the-badge&labelColor=000000&logo=streamlit&logoColor=DC1D47" />
</div>

<h3>🗄️ Databases</h3>
<div>
<img alt="MongoDB" src="https://img.shields.io/badge/MongoDB-000000?style=for-the-badge&labelColor=000000&logo=mongodb&logoColor=DC1D47" />
<img alt="Qdrant" src="https://img.shields.io/badge/Qdrant-000000?style=for-the-badge&labelColor=000000&logo=qdrant&logoColor=DC1D47" />
<img alt="Redis" src="https://img.shields.io/badge/Redis-000000?style=for-the-badge&labelColor=000000&logo=redis&logoColor=DC1D47" />
<img alt="SQLite" src="https://img.shields.io/badge/SQLite-000000?style=for-the-badge&labelColor=000000&logo=sqlite&logoColor=DC1D47" />
<img alt="SQL" src="https://img.shields.io/badge/SQL-000000?style=for-the-badge&labelColor=000000&logo=mysql&logoColor=DC1D47" />
<img alt="FAISS" src="https://img.shields.io/badge/FAISS-000000?style=for-the-badge&labelColor=000000&logo=meta&logoColor=DC1D47" />
</div>

<h3>📦 Messaging</h3>
<div>
<img alt="RabbitMQ" src="https://img.shields.io/badge/RabbitMQ-000000?style=for-the-badge&labelColor=000000&logo=rabbitmq&logoColor=DC1D47" />
<img alt="Kafka" src="https://img.shields.io/badge/Kafka-000000?style=for-the-badge&labelColor=000000&logo=apachekafka&logoColor=DC1D47" />
</div>

<h3>🔧 CI/CD &amp; Version Control</h3>
<div>
<img alt="Github" src="https://img.shields.io/badge/Github-000000?style=for-the-badge&labelColor=000000&logo=github&logoColor=DC1D47" />
<img alt="Github Actions" src="https://img.shields.io/badge/Github-Actions-000000?style=for-the-badge&labelColor=000000&logo=github-actions&logoColor=DC1D47" />
<img alt="Github CI" src="https://img.shields.io/badge/Github-CI-000000?style=for-the-badge&labelColor=000000&logo=github-actions&logoColor=DC1D47" />
<img alt="Git" src="https://img.shields.io/badge/Git-000000?style=for-the-badge&labelColor=000000&logo=git&logoColor=DC1D47" />
</div>

<h3>💻 DevOps &amp; Tools</h3>
<div>
<img alt="Docker" src="https://img.shields.io/badge/Docker-000000?style=for-the-badge&labelColor=000000&logo=docker&logoColor=DC1D47" />
<img alt="Docker Compose" src="https://img.shields.io/badge/Docker-Compose-000000?style=for-the-badge&labelColor=000000&logo=docker&logoColor=DC1D47" />
<img alt="Kubernetes" src="https://img.shields.io/badge/Kubernetes-000000?style=for-the-badge&labelColor=000000&logo=kubernetes&logoColor=DC1D47" />
<img alt="Linux" src="https://img.shields.io/badge/Linux-000000?style=for-the-badge&labelColor=000000&logo=linux&logoColor=DC1D47" />
<img alt="MLflow" src="https://img.shields.io/badge/MLflow-000000?style=for-the-badge&labelColor=000000&logo=mlflow&logoColor=DC1D47" />
<img alt="Weights &amp; Biases" src="https://img.shields.io/badge/Weights_%26_Biases-000000?style=for-the-badge&labelColor=000000&logo=weightsandbiases&logoColor=DC1D47" />
<img alt="CMake" src="https://img.shields.io/badge/CMake-000000?style=for-the-badge&labelColor=000000&logo=cmake&logoColor=DC1D47" />
<img alt="pytest" src="https://img.shields.io/badge/pytest-000000?style=for-the-badge&labelColor=000000&logo=pytest&logoColor=DC1D47" />
<img alt="NVIDIA GPU Operator" src="https://img.shields.io/badge/NVIDIA_GPU_Operator-000000?style=for-the-badge&labelColor=000000&logo=nvidia&logoColor=DC1D47" />
<img alt="JetPack" src="https://img.shields.io/badge/JetPack-000000?style=for-the-badge&labelColor=000000&logo=nvidia&logoColor=DC1D47" />
</div>

<h3>☁️ Cloud Providers</h3>
<div>
<img alt="AWS" src="https://img.shields.io/badge/AWS-000000?style=for-the-badge&labelColor=000000&logo=amazonaws&logoColor=DC1D47" />
<img alt="Google Cloud" src="https://img.shields.io/badge/Google-Cloud-000000?style=for-the-badge&labelColor=000000&logo=googlecloud&logoColor=DC1D47" />
<img alt="PaperSpace" src="https://img.shields.io/badge/PaperSpace-000000?style=for-the-badge&labelColor=000000&logo=paperspace&logoColor=DC1D47" />
</div>

<h3>🖥️ Hardware</h3>
<div>
<img alt="Nvidia Jetson" src="https://img.shields.io/badge/Nvidia-Jetson-000000?style=for-the-badge&labelColor=000000&logo=nvidia&logoColor=DC1D47" />
<img alt="Nvidia GPU" src="https://img.shields.io/badge/Nvidia-GPU-000000?style=for-the-badge&labelColor=000000&logo=nvidia&logoColor=DC1D47" />
<img alt="Raspberry Pi" src="https://img.shields.io/badge/Raspberry-Pi-000000?style=for-the-badge&labelColor=000000&logo=raspberrypi&logoColor=DC1D47" />
<img alt="Jetson Orin Nano / NX / AGX" src="https://img.shields.io/badge/Jetson_Orin_Nano_%2F_NX_%2F_AGX-000000?style=for-the-badge&labelColor=000000&logo=nvidia&logoColor=DC1D47" />
<img alt="Jetson Xavier NX / AGX" src="https://img.shields.io/badge/Jetson_Xavier_NX_%2F_AGX-000000?style=for-the-badge&labelColor=000000&logo=nvidia&logoColor=DC1D47" />
<img alt="RTX GPUs" src="https://img.shields.io/badge/RTX_GPUs-000000?style=for-the-badge&labelColor=000000&logo=nvidia&logoColor=DC1D47" />
<img alt="Axelera AIPU" src="https://img.shields.io/badge/Axelera_AIPU-000000?style=for-the-badge&labelColor=000000&logo=python&logoColor=DC1D47" />
<img alt="Coral Edge TPU" src="https://img.shields.io/badge/Coral_Edge_TPU-000000?style=for-the-badge&labelColor=000000&logo=google&logoColor=DC1D47" />
<img alt="Sony IMX500" src="https://img.shields.io/badge/Sony_IMX500-000000?style=for-the-badge&labelColor=000000&logo=sony&logoColor=DC1D47" />
</div>

<h2>🎓 Certifications</h2>

<p align="center">
<a href="https://credential.nvidia.com/30f0fac0-2848-40f1-8ae3-ea1eaa295bbf"><img height="150" src="assets/nvidia-nca-aiio.png" alt="NVIDIA-Certified Associate: AI Infrastructure and Operations badge, issued by NVIDIA to Keval Pandya" /></a>
<a href="https://www.credly.com/badges/6a30cfb1-a8ab-4850-bcd2-903a5593a426/public_url"><img height="150" src="https://images.credly.com/images/01c81db8-c1f5-41f6-b0f8-ac22442f8fa1/image.png" alt="NVIDIA-Certified Associate: Generative AI LLMs badge, issued by NVIDIA to Keval Pandya" /></a>
<a href="https://www.credential.net/930fa977-7ed2-475b-93ef-2c442c490d01"><img height="150" src="assets/tensorflow-developer-certificate.png" alt="TensorFlow Developer Certificate badge, issued by TensorFlow to Keval Pandya" /></a>
</p>

<p align="center">
<a href="https://credential.nvidia.com/30f0fac0-2848-40f1-8ae3-ea1eaa295bbf"><img alt="NVIDIA-Certified Associate: AI Infrastructure and Operations, 2026 to 2028" src="https://img.shields.io/badge/NVIDIA--Certified_Associate-AI_Infrastructure_and_Operations_%C2%B7_2026--2028-DC1D47?style=for-the-badge&labelColor=000000&logoColor=DC1D47&logo=nvidia" /></a>
<a href="https://www.credly.com/badges/6a30cfb1-a8ab-4850-bcd2-903a5593a426/public_url"><img alt="NVIDIA-Certified Associate: Generative AI LLMs, 2026 to 2028" src="https://img.shields.io/badge/NVIDIA--Certified_Associate-Generative_AI_LLMs_%C2%B7_2026--2028-DC1D47?style=for-the-badge&labelColor=000000&logoColor=DC1D47&logo=nvidia" /></a>
<a href="https://www.credential.net/930fa977-7ed2-475b-93ef-2c442c490d01"><img alt="TensorFlow Developer Certificate, 2024 to 2027" src="https://img.shields.io/badge/TensorFlow-Developer_Certificate_%C2%B7_2024--2027-DC1D47?style=for-the-badge&labelColor=000000&logoColor=DC1D47&logo=tensorflow" /></a>
</p>

<h2>🏅 Experience and community</h2>
<ul>
  <li><b>AI/ML Engineer</b>, WebOccult Technologies Pvt. Ltd., Ahmedabad (Nov 2023 – present). The Visionary award, March 2026.</li>
  <li>AI Programming with Python Nanodegree, Udacity, 2022</li>
  <li>B.E. in Information Technology, Shantilal Shah Engineering College, Bhavnagar (2019 – 2023)</li>
  <li><a href="https://ai.stackexchange.com/users/78733/keval-pandya">AI Stack Exchange</a>: <!--SE:START-->32 answers, 676 reputation<!--SE:END-->; ranked 10th by reputation on the site in 2024.</li>
  <li>Ultralytics YOLO contributor: <a href="https://github.com/ultralytics/ultralytics/pulls?q=is%3Apr+is%3Amerged+author%3AKeval-P">11 merged pull requests</a>, including <a href="https://github.com/ultralytics/ultralytics/pull/27509">#27509</a>, which makes non-maximum suppression about 10% faster on GPU, <a href="https://github.com/ultralytics/ultralytics/pull/27541">#27541</a>, which makes semantic segmentation <code>predict()</code> 1.3 to 1.56x faster on x86 CPUs, and <a href="https://github.com/ultralytics/ultralytics/pull/27543">#27543</a>, which makes rotated NMS 1.3 to 1.7x faster and the train/val preprocess 1.5 to 2x faster on x86, and <a href="https://github.com/ultralytics/ultralytics/pull/27902">#27902</a>, which lets TensorRT fuse YOLO12 area attention into its MHA kernel, making FP16 engines 8 to 9% faster with the same mAP.</li>
  <li>Open source: <!--OSS:START-->41 merged pull requests in 21 projects, including <a href="https://github.com/huggingface/transformers/pulls?q=is%3Apr+is%3Amerged+author%3AKeval-P">huggingface/transformers</a>, <a href="https://github.com/ultralytics/ultralytics/pulls?q=is%3Apr+is%3Amerged+author%3AKeval-P">ultralytics/ultralytics</a>, <a href="https://github.com/onnx/onnx/pulls?q=is%3Apr+is%3Amerged+author%3AKeval-P">onnx/onnx</a>, <a href="https://github.com/NVIDIA/TensorRT/pulls?q=is%3Apr+is%3Amerged+author%3AKeval-P">NVIDIA/TensorRT</a>, <a href="https://github.com/CVHub520/X-AnyLabeling/pulls?q=is%3Apr+is%3Amerged+author%3AKeval-P">CVHub520/X-AnyLabeling</a>, <a href="https://github.com/roboflow/rf-detr/pulls?q=is%3Apr+is%3Amerged+author%3AKeval-P">roboflow/rf-detr</a><!--OSS:END-->.</li>
</ul>

<h2>📈 GitHub stats</h2>
<p align="center">
<img height="170" src="assets/stats.svg" alt="Keval Pandya GitHub stats: commits, pull requests and repositories contributed to" />
<img height="170" src="assets/top-langs.svg" alt="Keval Pandya most used languages" />
</p>

<p align="center"><a href="https://github.com/Keval-P/Keval-P/actions/workflows/profile.yml"><img src="https://github.com/Keval-P/Keval-P/actions/workflows/profile.yml/badge.svg" alt="Profile CI" /></a></p>
<p align="center">⏰ <!--UPDATED:START-->Updated on Fri, 25 Dec 2026<!--UPDATED:END--></p>
