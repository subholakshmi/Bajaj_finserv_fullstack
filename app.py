from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/bfhl', methods=['POST'])
def bfhl():
    try:
        data = request.get_json()

        input_array = data.get("data", [])

        odd_numbers = []
        even_numbers = []
        alphabets = []
        special_characters = []
        sum_numbers = 0
        concat_chars = []

        for item in input_array:
            # Convert each item to string for uniform processing
            str_item = str(item)

            # Check if item is numeric (integer)
            if str_item.isdigit() or (str_item.startswith('-') and str_item[1:].isdigit()):
                num_value = int(str_item)
                sum_numbers += num_value
                # Even or odd
                if num_value % 2 == 0:
                    even_numbers.append(str_item)
                else:
                    odd_numbers.append(str_item)
            else:
                # Check each char for alphabets or special characters
                for ch in str_item:
                    if ch.isalpha():
                        alphabets.append(ch.upper())
                        concat_chars.append(ch)
                    else:
                        special_characters.append(ch)

        # Create concat_string: reverse order of collected alphabets, alternating caps
        concat_string = ""
        concat_chars_reversed = concat_chars[::-1]
        for i, ch in enumerate(concat_chars_reversed):
            if i % 2 == 0:
                concat_string += ch.upper()
            else:
                concat_string += ch.lower()

        response = {
            "is_success": True,
            "user_id": "subholakshmi_biswas_21062001",  # Customize your full name and DDMMYYYY DOB here
            "email": "subholakshmibiswas444@gmail.com",
            "roll_number": "22BCB0107",
            "odd_numbers": odd_numbers,
            "even_numbers": even_numbers,
            "alphabets": alphabets,
            "special_characters": special_characters,
            "sum": str(sum_numbers),
            "concat_string": concat_string
        }

        return jsonify(response)

    except Exception as e:
        return jsonify({"is_success": False, "error": str(e)})

if __name__ == "__main__":
    app.run(debug=True)
