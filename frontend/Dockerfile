# Pull the base image
FROM node:22-alpine

WORKDIR /app

# Copy package files
COPY package*.json ./

# Install dependencies
RUN npm install

# Copy source
COPY . .

# Build the app
RUN npm run build
RUN npm run generate   # if you need static files

# Serve the app with Nuxt built-in server
# EXPOSE 3000

# CMD ["npm", "run", "start"]  # or "npm run preview" for static generate
