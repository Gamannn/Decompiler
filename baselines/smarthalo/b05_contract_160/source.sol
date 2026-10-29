pragma solidity >=0.8.0;

contract OptimizedContract {
string public constant METRIC_NAME = "One Metric That Matters";

uint256 public constant METRIC_THRESHOLD = 350000000000000000000000000;

uint256 public constant MAX_VALUE = 500000000000000000000000000;

uint256 public constant MIN_VALUE = 18;

string public constant SYMBOL = "OMTM";

mapping(address => uint256) public userMetrics;

uint256 public totalMetrics;

address public owner;

event MetricUpdated(address indexed user, uint256 newMetric);

event TransferFailed();

function updateUserMetric(address user, uint256 newMetric) public returns (bool) {
        require(newMetric <= MAX_VALUE && newMetric >= MIN_VALUE, "Invalid metric value");
        userMetrics[user] = newMetric;
        emit MetricUpdated(user, newMetric);
        return true;
    }

function transferFunds() public returns (bool) {
        require(msg.sender == owner, "Only the owner can call this function");
        (bool success, ) = payable(owner).call{value: address(this).balance}("");
        if (!success) {
            emit TransferFailed();
            return false;
        }
        return true;
    }
}
