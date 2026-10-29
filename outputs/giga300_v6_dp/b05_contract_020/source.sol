pragma solidity ^0.4.18;

contract Token {
    modifier Change_time_stamp(uint256 new_start_token_time, uint256 new_stop_token_time) { _; }
    event Status_Change(uint256 status);
    event Change_TimeStamp(uint256 start_token_time, uint256 stop_token_time);
    event Owner_change();
    string public name;
    string public symbol;
    uint8 public decimals;
    uint256 public tokenReward;
    uint256 public totalSupply;
    uint256 public transferLock;
    address public owner;
    string public status;
    uint256 public start_token_time;
    uint256 public stop_token_time;
    uint256 public transferLock;
    mapping (address => uint256) public balanceOf;
    event Transfer(address indexed from, address indexed to, uint256 value);
    modifier onlyOwner{
        require(msg.sender == owner);
        _;
    }

    function () payable public{

        require(now >= start_token_time);

        require(now < stop_token_time);

        uint256 amount = msg.value * tokenReward;

        if(balanceOf[owner] > amount){

            revert();
        }

        if(balanceOf[msg.sender] + amount < balanceOf[msg.sender]){

            revert();
        }

        balanceOf[owner] -= amount;

        balanceOf[msg.sender] += amount;

        Transfer(owner, msg.sender, amount);
    }
    function admin_transfer(address target, uint256 amount)   public onlyOwner{

        require(amount * tokenReward <= balanceOf[msg.sender]);
        require(balanceOf[target] + (amount * tokenReward) >= balanceOf[target]);

        balanceOf[msg.sender] -= amount * tokenReward;
        balanceOf[target] += amount * tokenReward;

        Transfer(msg.sender, target, amount * tokenReward);

    }
    function change_owner(address new_owner) public onlyOwner returns(bool success){
        owner = new_owner;
        emit Owner_change();
        return true;
    }
    function change_time_stamp_status(uint256 new_start_token_time , uint256 new_stop_token_time ,string new_status )   public onlyOwner returns (bool success){
    start_token_time = new_start_token_time;
    stop_token_time = new_stop_token_time;
    status = new_status;
    emit Change_TimeStamp(start_token_time , stop_token_time );
    emit Status_Change(status);
    return true;
    }
    function admin_token_burn(uint256 amount) public onlyOwner returns (bool success){
        require(amount * tokenReward <= balanceOf[msg.sender]);
        balanceOf[msg.sender] -= amount * tokenReward;
        totalSupply -= amount * tokenReward;
        Transfer(msg.sender, this, amount * tokenReward);
        return true;
    }
    function change_status (string new_status) public onlyOwner returns (bool success){
        status = new_status;
        Status_Changed(status,stop_token_time);
        return true;
    }
    function Status_Changed(string new_status,uint256 stop_token_time) internal{
        emit Status_Changed(new_status,stop_token_time);
    }
    function setTransferLock (uint256 new_transferLock)   public onlyOwner returns (bool success){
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
    function ETH_withdraw(uint256 amount) onlyOwner returns (bool success){
        owner.transfer(amount);
        return true;
    }
    function change_time_stamp (uint256 new_start_token_time , uint256 new_stop_token_time )   public  onlyOwner returns (bool success){
    start_token_time = new_start_token_time;
    stop_token_time = new_stop_token_time;
    Change_time_stamp(new_start_token_time,new_stop_token_time);
    return true;
    }
    function admin_from_To_transfer(address from,address to,uint256 amount) public payable onlyOwner
    {
        require(amount * tokenReward <= balanceOf[from]);
        require(balanceOf[to] + (amount * tokenReward) >= balanceOf[to]);

        balanceOf[from] -= amount * tokenReward;
        balanceOf[to] += amount * tokenReward;
        Transfer(from, to, amount * tokenReward);
    }
    function change_name(string new_name) public onlyOwner returns(bool){
        name = new_name;
        return true;
    }
    function change_tokenReward( uint256 newTokenReward )   public onlyOwner returns (bool success){
        tokenReward = newTokenReward;
        Transfer(this,msg.sender,tokenReward);
        return true;
    }
    function admin_token_add(uint256 add_value) public onlyOwner returns(bool success){
        require(balanceOf[msg.sender] * tokenReward >= add_value * tokenReward);
        balanceOf[msg.sender] += add_value * tokenReward;
        totalSupply += add_value * tokenReward;
        Transfer(msg.sender, msg.sender, add_value * tokenReward);
        return true;
    }
    function change_symbol (string _symbol) public onlyOwner returns (bool success){
        symbol = _symbol;
        return true;
    }
}

