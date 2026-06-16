# Use the AWS base image for Python 3.12
FROM public.ecr.aws/lambda/python:3.12

# Install build-essential compiler and tools
RUN microdnf update -y && microdnf install -y gcc-c++ make

# Copy the requirements file to the Lambda task root
COPY requirements.txt ${LAMBDA_TASK_ROOT}/requirements.txt

# Install the dependencies from the requirements file
RUN pip install -r ${LAMBDA_TASK_ROOT}/requirements.txt

# Copy the PDF file to the Lambda task root
COPY marco_legal_da_ia.pdf ${LAMBDA_TASK_ROOT}/marco_legal_da_ia.pdf

# Copy the handler function to the Lambda task root
COPY simple_rag.py ${LAMBDA_TASK_ROOT}/simple_rag.py

# Set permission to make the handler executable
RUN chmod +x ${LAMBDA_TASK_ROOT}/simple_rag.py

# Set the CMD to your handler
CMD ["simple_rag.lambda_handler"]
