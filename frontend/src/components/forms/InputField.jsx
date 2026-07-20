function InputField({
  type,
  placeholder,
  value,
  onChange
}) {
  return (
    <input
      type={type}
      placeholder={placeholder}
      value={value}
      onChange={onChange}
      className="w-full border border-slate-300 rounded-lg px-4 py-3 outline-none focus:border-indigo-600"
    />
  );
}

export default InputField;