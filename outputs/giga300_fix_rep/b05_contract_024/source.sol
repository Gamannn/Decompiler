pragma solidity ^0.4.24;

contract TextService {
    address public owner;
    uint256 public costWei;
    bool public enabled;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }
    event CostChanged(uint256 newCostWei);

    function enableContract() external onlyOwner {
    	enabled = true;
    	emit LogText("Texting has been enabled");
    }
    function withdraw() external onlyOwner {
        owner.transfer(address(this).balance);
    }
    function pauseContract() external onlyOwner {
    	enabled = false;
    	emit TextingHasBeenDisabled();
    }
    function changeCost(uint256 _newCostWei) public onlyOwner {
      costWei = _newCostWei;
      emit CostChanged(_newCostWei);
    }
    function transferOwnership(address newOwner) public onlyOwner {
      emit OwnershipTransferred(owner, newOwner);
      owner = newOwner;
    }
    function sendText(string _phoneNumber, string _textMessage) public payable {

    	require(enabled);

    	require(msg.value >= costWei);

    	_text(_phoneNumber, _textMessage);
    }
    function _text(string _phoneNumber, string _textMessage) internal {

    	bytes memory phoneNumberBytes = bytes(_phoneNumber);
    	bytes memory textMessageBytes = bytes(_textMessage);

    	if(phoneNumberBytes.length > 0 && textMessageBytes.length > 0){

    		emit LogSendText(_phoneNumber, _textMessage);
    	}else{

    		emit LogSendText("", _textMessage);
    	}
    }
}

