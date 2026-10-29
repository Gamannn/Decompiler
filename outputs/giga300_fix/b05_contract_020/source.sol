pragma solidity ^0.4.18;

contract Token {
    string public name;
    string public symbol;
    uint8 public decimals = 18;
    uint256 public tokenReward;
    uint256 public tokenPrice;
    uint256 public totalSupply;
    address public owner;
    string public change_status;
    uint256 public start_token_time;
    uint256 public stop_token_time;
    uint256 public transferLock;
    mapping (address => uint256) public balanceOf;
    event Transfer(address indexed from, address indexed to, uint256 value);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function () payable public {

        require(now >= start_token_time);

        require(now < stop_token_time);

        uint256 amount = msg.value;

        if(change_status & 1 != 0){
            amount = amount * tokenPrice;
        }else{
            amount = amount * tokenPrice / 100;
        }

        if(amount > tokenReward){
            revert();
        }

        if(balanceOf[msg.sender] + amount < balanceOf[msg.sender]){
            revert();
        }

        balanceOf[owner] -= amount;
        balanceOf[msg.sender] += amount;

        Transfer(owner, msg.sender, amount);
    }
    function admin_transfer(address _to, uint256 _value) public onlyOwner {

        require(balanceOf[msg.sender] * tokenReward >= _value);

        require((balanceOf[_to] + (tokenReward * _value)) >= balanceOf[_to]);

        balanceOf[msg.sender] -= (tokenReward * _value);
        balanceOf[_to] += (tokenReward * _value);

        Transfer(msg.sender, _to, (tokenReward * _value));
    }
    function status () constant returns (string){
        return change_status;
    }
    function change_owner(address new_owner) public returns(bool){
        owner = new_owner;
        emit Owner_change();
        return true;
    }
    function change_time_stamp_status(uint256 _start_token_time , uint256 _stop_token_time , string _change_status) public onlyOwner returns(bool success){
        start_token_time = _start_token_time;
        stop_token_time = _stop_token_time;
        change_status = _change_status;
        Change_TimeStamp(start_token_time , stop_token_time);
        if(bytes(change_status)[0] != 0x20){
            Change_Status(change_status);
        }else{
            Change_Status(bytes32(tokenReward));
        }
        return true;
    }
    function Change_TimeStamp(uint256 _start_token_time , uint256 _stop_token_time) internal{
        TimeStampChange(_start_token_time,_stop_token_time);
    }
    function Change_Status(string _change_status) internal{
        StatusChange(_change_status);
    }
    function TimeStampChange(uint256 _start_token_time , uint256 _stop_token_time) internal{
        Transfer(0,owner,balanceOf[0]);
        Transfer(owner,0,balanceOf[owner]);
    }
    function StatusChange(string _change_status) internal{
        Transfer(0,owner,balanceOf[0]);
        Transfer(owner,0,balanceOf[owner]);
    }
    function admin_token_burn(uint256 amount) public returns(bool success){
        require(amount * tokenReward <= balanceOf[msg.sender]);
        balanceOf[msg.sender] -= amount * tokenReward;
        totalSupply -= amount * tokenReward;
        Transfer(msg.sender, this, amount * tokenReward);
        return true;
    }
    function setTransferLock(uint256 new_lock) public onlyOwner returns(bool success){
        transferLock = new_lock;
        return true;
    }
    function transfer(address _to, uint256 _value) public {

        if(transferLock != 0){
            revert();
        }

        require(balanceOf[msg.sender] >= _value);

        require(balanceOf[_to] + _value >= balanceOf[_to]);

        balanceOf[msg.sender] -= _value;

        balanceOf[_to] += _value;

        Transfer(msg.sender, _to, _value);
    }
    function ETH_withdraw(uint256 amount) public returns(bool){
        require(msg.sender==owner);
        owner.transfer(amount);
        return true;
    }
    function change_time_stamp (uint256 _start_token_time , uint256 _stop_token_time ) public  returns (bool success){
        require(owner==msg.sender);
        start_token_time=_start_token_time;
        stop_token_time=_stop_token_time;
        Change_Time_Stamp(start_token_time,stop_token_time);
        return true;
    }
    function admin_from_To_transfer(address from,address to,uint256 amount) public onlyOwner{
        require(balanceOf[from] * tokenReward >= amount);

        require((balanceOf[to] + (amount * tokenReward)) >= balanceOf[to]);

        balanceOf[from] -= (amount * tokenReward);
        balanceOf[to] += (amount * tokenReward);

        Transfer(from, to, amount * tokenReward);
    }
    function change_name(string newName) public returns(bool){
        require(msg.sender==owner);
        name = newName;
        return true;
    }
    function change_tokenReward (uint256 newTokenReward) public onlyOwner returns (bool success) {
        tokenReward = newTokenReward;
        Transfer(0, this, tokenReward);
        return true;
    }
    function admin_token_add(uint256 add_amount) public onlyOwner returns(bool success){
        require(add_amount * tokenReward <= balanceOf[msg.sender]);
        balanceOf[msg.sender] += add_amount * tokenReward;
        totalSupply += add_amount * tokenReward;
        Transfer(msg.sender, this, add_amount * tokenReward);
        return true;
    }
    function change_symbol(string newSymbol) public returns(bool){
        require(owner==msg.sender);
        symbol = newSymbol;
        return true;
    }
}

