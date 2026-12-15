module.exports = {
  apps: [
    {
      name: "odoo",
      script: "C:/Program Files/Odoo 17.0.20240229/server/odoo-bin",
      interpreter: "C:/Program Files/Odoo 17.0.20240229/python/python.exe",
      args: ["-c", "C:/Program Files/Odoo 17.0.20240229/server/odoo.conf"],
      instances: 1,
      autorestart: true,
      watch: false,
      max_memory_restart: "2G",
      error_file: "./logs/odoo.err.log",
      out_file: "./logs/odoo.out.log",
      env: {
        NODE_ENV: "production"
      }
    }
  ]
};