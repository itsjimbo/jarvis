FROM node:lts-alpine
RUN apk add --no-cache python3 py3-pip  cmake build-base
WORKDIR /app
COPY package.json /app
RUN cd /app && npm install
COPY . .
CMD ["npm", "start"]