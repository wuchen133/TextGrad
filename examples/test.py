# !pip install textgrad # you might need to restart the notebook after installing textgrad

from textgrad.engine import get_engine
from textgrad import Variable
from textgrad.optimizer import TextualGradientDescent
from textgrad.loss import TextLoss
from dotenv import load_dotenv
load_dotenv()

x = Variable("A sntence with a typo", role_description="The input sentence", requires_grad=True)

engine = get_engine("qwen-flash")
print(engine.generate("你是谁?"))