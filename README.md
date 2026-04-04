# Auto Money API

Fully automated income system - deploy once, earn forever.

## How It Works

1. Deploy API to free hosting
2. List on RapidAPI (automatic billing)
3. Or sell API keys directly
4. Zero manual work required

## API Endpoints

### Free Tier
- 10 requests per day
- No API key required

### Paid Tier
- Unlimited requests
- One-time payment or subscription

## Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | / | Service info |
| POST | /hash | SHA256 hash |
| GET | /timestamp | Unix timestamp |
| GET | /uuid | Generate UUID |
| POST | /validate | Email validation |
| POST | /upgrade | Get paid key |

## Example Usage

```bash
# Free usage
curl -X POST https://your-app.herokuapp.com/hash -H "Content-Type: application/json" -d '{"text":"hello"}'

# With API key
curl -X POST https://your-app.herokuapp.com/hash -H "X-API-Key: your-key" -H "Content-Type: application/json" -d '{"text":"hello"}'
```

## Deploy to Free Hosting

### Heroku (550 free hours/month)

```bash
# Install Heroku CLI
brew tap heroku/brew && brew install heroku

# Login
heroku login

# Create app
heroku create your-api-name

# Deploy
git init
git add .
git commit -m "Initial"
heroku git:remote -a your-api-name
git push heroku main

# Your API is now live at:
# https://your-api-name.herokuapp.com
```

### Render (free tier)

1. Visit https://render.com
2. Sign up (free)
3. Click "New +" → "Web Service"
4. Connect GitHub repo
5. Select this repo
6. Click "Deploy"
7. Auto-deploys on push

### Railway (free $5 credit)

```bash
# Install Railway CLI
npm install -g railway

# Login
railway login

# Deploy
cd /path/to/this/repo
railway up

# Get your API URL from Railway dashboard
```

## Monetization

### Option 1: RapidAPI (Recommended)

1. Sign up at https://rapidapi.com
2. Click "Add New API"
3. Fill in details:
   - Name: Auto Money API
   - Description: Developer utilities API
   - Category: Developer Tools
4. Set pricing:
   - Free: 10 requests/day
   - Basic: $5/month, 1000 requests/day
   - Pro: $20/month, unlimited
5. RapidAPI handles:
   - Automatic billing
   - API key management
   - Usage tracking
   - Payments
6. Zero manual work!

### Option 2: Sell API Keys Directly

1. Create payment page
2. After payment, automatically call /upgrade
3. Send key to customer
4. Passive income

### Option 3: Subscription

Use Stripe/PayPal for recurring billing:
- Monthly: $9/month
- Yearly: $90/year (save 17%)
- Lifetime: $199

## Expected Income

- 100 free users → 5% convert to paid = 5 customers
- 5 customers × $5/month = $25/month passive
- Scale to 1000 users → $250/month

## Support

For issues or questions, create a GitHub issue.
