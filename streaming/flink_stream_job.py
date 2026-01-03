from pyflink.datastream import StreamExecutionEnvironment
from pyflink.datastream.connectors.kafka import KafkaSource
from pyflink.common.serialization import SimpleStringSchema
import joblib, json, pandas as pd

model = joblib.load("model/logistics_delay_model.pkl")

env = StreamExecutionEnvironment.get_execution_environment()

source = KafkaSource.builder()     .set_bootstrap_servers("localhost:9092")     .set_topics("logistics_stream")     .set_value_only_deserializer(SimpleStringSchema())     .build()

ds = env.from_source(source, None, "Kafka")

def predict(value):
    data = json.loads(value)
    df = pd.DataFrame([data])
    pred = model.predict(df)[0]
    return f"Delay={pred} | {data}"

ds.map(predict).print()
env.execute("SmartLogisticsFlink")
