FROM node:18-alpine

WORKDIR /app

# Install dependencies
COPY src/frontend/package*.json ./
RUN npm install

# Copy source code
COPY src/frontend/ ./

# Expose port
EXPOSE 3000

# Run the application
CMD ["npm", "run", "dev"] 