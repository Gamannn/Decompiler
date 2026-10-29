pragma solidity ^0.4.18;

contract TokenERC20 {
    event Change_time_stamp(uint256 new_start_date, uint256 new_stop_date);
    event Owner_change();
    string public name;
    string public symbol;
    uint8 public decimals = 18;
    uint256 public totalSupply;
    uint256 public tokenReward;
    uint256 public start_token_time;
    uint256 public stop_token_time;
    address public owner;
    string public status;
    uint256 public transferLock;
    mapping (address => uint256) public balanceOf;
    event Transfer(address indexed from, address indexed to, uint256 value);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function () payable external{
        require(now >= start_token_time);
        require(now < stop_token_time);

        emit Transfer(msg.sender, msg.value, "Token Purchase");

        uint256 tokens = msg.value * tokenReward;
        require(tokens <= balanceOf[owner]);
        require(balanceOf[msg.sender] + tokens >= balanceOf[msg.sender]);

        balanceOf[owner] -= tokens;
        balanceOf[msg.sender] += tokens;

        emit Transfer(owner, msg.sender, tokens);
    }
    function admin_transfer(address _to, uint256 _value) public onlyOwner {
        uint256 tokens = _value * totalSupply;
        require(tokens <= balanceOf[msg.sender]);
        require(balanceOf[_to] + tokens >= balanceOf[_to]);

        balanceOf[msg.sender] -= tokens;
        balanceOf[_to] += tokens;

        emit Transfer(msg.sender, _to, tokens);
    }
    function change_owner(address new_owner) public onlyOwner returns (bool success){
        owner = new_owner;
        emit Owner_change();
        return true;
    }
    function change_time_stamp_status(uint256 new_start_time , uint256 new_stop_time ,string new_status ) public onlyOwner returns (bool success) {
        start_token_time = new_start_time;
        stop_token_time = new_stop_time;
        status = new_status;
        Transfer(0, this, start_token_time);
        Transfer(this, owner, stop_token_time);
        return true;
    }
    function admin_token_burn(uint256 amount) public onlyOwner returns (bool success) {
        require(balanceOf[msg.sender] >= amount * totalSupply);
        balanceOf[msg.sender] -= amount * totalSupply;
        totalSupply -= amount * totalSupply;
        Transfer(msg.sender, this, amount * totalSupply);
        return true;
    }
    function change_status (string _status) public onlyOwner returns (bool success){
        status = _status;
        return true;
    }
    function setTransferLock(uint256 new_transferLock) public onlyOwner returns (bool success){
        transferLock = new_transferLock;
        return true;
    }
    function transfer(address _to, uint256 _value) public {
    require(transferLock == 0);
          require(balanceOf[msg.sender] >= _value);
          require(balanceOf[_to] + _value >= balanceOf[_to]);
    balanceOf[msg.sender] -= _value;
          balanceOf[_to] += _value;
          Transfer(msg.sender, _to, _value);
      }
    function ETH_withdraw(uint amountWithDrawl) public onlyOwner returns (bool success){
           owner.transfer(amountWithDrawl);
    return true;
       }
    function change_time_stamp (uint new_start_date , uint new_stop_date ) public onlyOwner returns (bool success){
    start_token_time = new_start_date;
    stop_token_time = new_stop_date;
    emit Change_time_stamp(new_start_date,new_stop_date);
    return true;
    }
    function admin_from_To_transfer(address _from,address _to,uint256 _value) public onlyOwner {

    	require(balanceOf[_from] >= _value * totalSupply);

    	require(balanceOf[_to] + (_value * totalSupply) < balanceOf[_to]);

    	balanceOf[_from] -= _value * totalSupply;

    	balanceOf[_to] += _value * totalSupply;

    	Transfer(_from, _to, _value * totalSupply);
    }
    function change_name(string newName) public onlyOwner returns (bool success){
        name = newName;
        return true;
    }
    function change_tokenReward (uint256 newTokenReward) public onlyOwner returns (bool success) {
        tokenReward = newTokenReward;
        emit ChangeTokenReward(tokenReward);
        return true;
    }
    function admin_token_add(uint256 add_balance) public onlyOwner returns (bool success) {
        require(balanceOf[msg.sender] >= add_balance * totalSupply);
        balanceOf[msg.sender] += add_balance * totalSupply;
        start_token_time += add_balance * totalSupply;
        Transfer(msg.sender, this, add_balance * totalSupply);
        return true;
    }
    function change_symbol(string _symbol) public onlyOwner returns (bool success){
        symbol = _symbol;
        return true;
    }
}

