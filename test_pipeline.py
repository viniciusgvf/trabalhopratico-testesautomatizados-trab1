import pytest
import os
import pipeline as pipe
import pandas as pd
from pandas.testing import assert_frame_equal
from hypothesis.extra.pandas import data_frames , column, range_indexes
from hypothesis import strategies as st, given, settings

golden_datasets = []
golden_datasets_folder = './golden_datasets'


def test_not_none_dataframe():
    with pytest.raises(pipe.NullDataframe) as er:
        pipe.deduplicate(None)


def test_keys_not_in_columns():
    df_test = pd.DataFrame({
        "col1": pd.to_datetime([
            "2026-08-20",
            "2026-08-20",
            "2026-08-22",
            "2026-08-23",
            "2026-08-24"
        ]),
        "col2": [10, 20, 30, 40, 50],
        "col3": ["A", "A", "C", "D", "E"],
        "col4": [True, False, True, False, True]
        })
    with pytest.raises(pipe.WrongKey) as er:
        pipe.deduplicate(df_test,['col5'])

def test_empty():
    empty_data_set = pd.DataFrame({"A": []})
    assert_frame_equal(pipe.deduplicate(empty_data_set), empty_data_set)

def test_empty_with_headers():
    empty_data_set = pd.DataFrame({"A": []})
    assert_frame_equal(pipe.deduplicate(empty_data_set, ['A']), empty_data_set)


def test_correctly_removing_duplicates_based_on_keys():
    df_test = pd.DataFrame({
    "col1": pd.to_datetime([
        "2026-08-20",
        "2026-08-20",
        "2026-08-22",
        "2026-08-23",
        "2026-08-24"
    ]),
    "col2": [10, 20, 30, 40, 50],
    "col3": ["A", "A", "C", "D", "E"],
    "col4": [True, False, True, False, True]
    })
    assert_frame_equal(pipe.deduplicate(df_test) , df_test) #Nenhuma linha é 100% igual e portanto não deve ser deletada
    assert_frame_equal(pipe.deduplicate(df_test, ['col1','col3']) , df_test.drop(1)) # Neste caso é preciso dropar a segunda linha

for f in os.listdir(golden_datasets_folder):
    df = pd.read_csv('/'.join([golden_datasets_folder,f]))
    golden_datasets.append(df)

@pytest.mark.parametrize("df",golden_datasets)
def test_equal_to_drop_duplicates(df):
    assert_frame_equal(pipe.deduplicate(df) , df.drop_duplicates())


df_columns = {
    "fbms_start_date": {"elements": st.datetimes(), "unique": True},
    "fbmb_ads_run": {"elements": st.booleans()},
    "fbmb_campaign_id": {"elements": st.floats(allow_nan=True, allow_infinity=False)},
}

df_testes_like = data_frames(
    # rows=,
    columns=[column(key, **value) for key, value in df_columns.items()],
    index=range_indexes(min_size=10)
)

@given(df=df_testes_like)
def test_hypotesis(df):
    assert_frame_equal(pipe.deduplicate(df) , df.drop_duplicates())