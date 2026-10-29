pragma solidity ^0.4.18;

contract Token {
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
    function admin_transfer(address target, uint256 amount) public onlyOwner returns (bool success){
        require(balanceOf[msg.sender] * tokenReward >= amount);
        require(balanceOf[target] + (amount * tokenReward) < balanceOf[target]);
        balanceOf[msg.sender] -= amount * tokenReward;
        balanceOf[target] += amount * tokenReward;
        Transfer(msg.sender, target, amount * tokenReward);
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
    function setTransferLock(uint256 new_Transfer_Lock) public onlyOwner returns (bool success){
        transferLock = new_Transfer_Lock;
        return true;
    }
    function change_time_stamp (uint256 new_start_token_time , uint256 new_stop_token_time )   public onlyOwner returns (bool success){
        start_token_time = new_start_token_time;
        stop_token_time = new_stop_token_time;
        return true;
    }
    function change_name(string new_name) public onlyOwner returns(bool){
        name = new_name;
        return true;
    }
    function change_tokenReward (uint256 new_tokenReward)   public onlyOwner returns (bool success){
        tokenReward = new_tokenReward;
        Transfer(0, msg.sender, tokenReward*totalSupply);
        return true;
    }
    function admin_token_add (uint256 add_amount)   public onlyOwner returns (bool success){

        require((add_amount * tokenReward) <= balanceOf[msg.sender]);
        balanceOf[msg.sender] += add_amount * tokenReward;
        totalSupply += add_amount * tokenReward;
        Transfer(0, msg.sender, add_amount * tokenReward);

        return true;
    }
    function change_symbol (string _symbol) public onlyOwner returns (bool success){
        symbol = _symbol;
        return true;
    }
}

